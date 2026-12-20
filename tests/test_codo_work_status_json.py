"""Offline tests for `codo work status --json` (#80): the state of a marathon for scripts and status bars."""
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import izolacja  # noqa: E402,F401

CODO = os.environ.get("CODO_FILE") or str(Path(__file__).resolve().parents[1] / "codo")
loader = importlib.machinery.SourceFileLoader("codo_work_status_json", CODO)
spec = importlib.util.spec_from_loader(loader.name, loader)
cli = importlib.util.module_from_spec(spec)
loader.exec_module(cli)

FIELDS = ["goal", "status", "pid", "started", "updated", "segments", "steps", "spent", "budget", "queue"]


def strict_json(text):
    """json.loads that refuses NaN and Infinity, which are not JSON."""
    def refuse(name):
        raise ValueError(f"not JSON: {name}")
    return json.loads(text, parse_constant=refuse)


def dead_pid():
    proc = subprocess.Popen([sys.executable, "-c", "pass"])
    proc.wait()
    return proc.pid


def run_main(*argv):
    out = io.StringIO()
    with patch.object(cli.sys, "argv", ["codo", *argv]), contextlib.redirect_stdout(out):
        code = cli.main()
    return code, out.getvalue()


def state(**over):
    st = {"goal": "migrate the API to v2", "status": "running", "pid": os.getpid(),
          "started": "2026-12-20 09:00:00", "updated": "2026-12-20 11:30:00",
          "segments": 3, "steps": 120, "spent": 40, "budget": 500, "hours": 8.0}
    st.update(over)
    return st


class WorkStatusJson(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="codo-work-json-")).resolve()
        self.addCleanup(shutil.rmtree, self.root, True)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.root)
        p = patch.object(cli, "_ensure_codo_command", side_effect=AssertionError("work status JSON should be read-only"))
        p.start()
        self.addCleanup(p.stop)

    def write(self, name, data, raw=False):
        d = self.root / ".doma" / "work"
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(data if raw else json.dumps(data), encoding="utf-8")

    def test_no_work_prints_status_none_and_exits_1(self):
        code, out = run_main("work", "status", "--json")
        self.assertEqual(code, 1)
        self.assertEqual(out.strip(), '{"status": "none"}')
        self.assertEqual(strict_json(out), {"status": "none"})

    def test_broken_state_file_counts_as_no_work(self):
        self.write("stan.json", "{not json", raw=True)
        code, out = run_main("work", "status", "--json")
        self.assertEqual((code, strict_json(out)), (1, {"status": "none"}))
        self.write("stan.json", ["not", "an", "object"])
        code, out = run_main("work", "status", "--json")
        self.assertEqual((code, strict_json(out)), (1, {"status": "none"}))

    def test_running_with_live_process(self):
        self.write("stan.json", state())
        code, out = run_main("work", "status", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(len(out.strip().splitlines()), 1)
        data = strict_json(out)
        self.assertEqual(list(data), FIELDS)
        self.assertEqual(data, {"goal": "migrate the API to v2", "status": "running", "pid": os.getpid(),
                                "started": "2026-12-20 09:00:00", "updated": "2026-12-20 11:30:00",
                                "segments": 3, "steps": 120, "spent": 40, "budget": 500, "queue": []})

    def test_running_with_dead_process_is_interrupted(self):
        pid = dead_pid()
        self.write("stan.json", state(pid=pid))
        code, out = run_main("work", "status", "--json")
        self.assertEqual(code, 0)
        data = strict_json(out)
        self.assertEqual(data["status"], "interrupted")
        self.assertEqual(data["pid"], pid)

    def test_finished_status_is_kept_as_stored(self):
        self.write("stan.json", state(status="zakończona", pid=dead_pid()))
        code, out = run_main("work", "status", "--json")
        self.assertEqual((code, strict_json(out)["status"]), (0, "zakończona"))
        self.write("stan.json", state(status="zatrzymana", pid=dead_pid()))
        code, out = run_main("work", "status", "--json")
        self.assertEqual((code, strict_json(out)["status"]), (0, "zatrzymana"))

    def test_queue_lists_queued_goals(self):
        self.write("stan.json", state(status="zakończona"))
        self.write("kolejka.json", ["update the docs", "add tests for the parser", 7, None])
        code, out = run_main("work", "status", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(strict_json(out)["queue"], ["update the docs", "add tests for the parser"])

    def test_queue_that_is_not_a_list_is_empty(self):
        self.write("stan.json", state(status="zakończona"))
        self.write("kolejka.json", {"goal": "x"})
        code, out = run_main("work", "status", "--json")
        self.assertEqual((code, strict_json(out)["queue"]), (0, []))

    def test_output_is_strict_json_with_odd_values(self):
        # stan.json is read with json.loads, which accepts NaN and Infinity; the output must not carry them.
        self.write("stan.json", '{"goal": 5, "status": "running", "pid": true, "started": null, "updated": [],'
                                ' "segments": "3", "steps": NaN, "spent": Infinity, "budget": -Infinity}', raw=True)
        code, out = run_main("work", "status", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(strict_json(out), {"goal": None, "status": "interrupted", "pid": None, "started": None,
                                            "updated": None, "segments": None, "steps": None, "spent": None,
                                            "budget": None, "queue": []})

    def test_only_listed_fields_leave_the_state_file(self):
        self.write("stan.json", state(status="zakończona", finished="2026-12-20 12:00:00", secret="example-token"))
        code, out = run_main("work", "status", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(list(strict_json(out)), FIELDS)
        self.assertNotIn("example-token", out)

    def test_non_ascii_goal_round_trips(self):
        self.write("stan.json", state(goal="przenieś API na v2 — zażółć"))
        code, out = run_main("work", "status", "--json")
        self.assertEqual((code, strict_json(out)["goal"]), (0, "przenieś API na v2 — zażółć"))

    def test_dir_flag_reads_the_other_folder(self):
        other = self.root / "project"
        (other / ".doma" / "work").mkdir(parents=True)
        (other / ".doma" / "work" / "stan.json").write_text(json.dumps(state(status="zakończona")), encoding="utf-8")
        code, out = run_main("work", "status", "--json", "--dir", str(other))
        self.assertEqual((code, strict_json(out)["status"]), (0, "zakończona"))

    def test_plain_work_status_keeps_the_text_panel(self):
        with patch.object(cli, "_ensure_codo_command", return_value=False), \
                patch.object(cli, "work_status", return_value=0) as text, \
                patch.object(cli, "work_status_json") as as_json:
            code, _ = run_main("work", "status")
        self.assertEqual(code, 0)
        text.assert_called_once_with()
        as_json.assert_not_called()


class WorkStatusJsonProcess(unittest.TestCase):
    """The real command in a fresh HOME and DOMA_CONFIG_DIR: only JSON on stdout."""

    def run_codo(self, cwd, home):
        env = {**os.environ, "HOME": str(home), "DOMA_CONFIG_DIR": str(home / ".config" / "doma"), "CODO_LANG": "en"}
        return subprocess.run([sys.executable, CODO, "work", "status", "--json"], env=env, cwd=str(cwd),
                              stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)

    def test_command_line(self):
        root = Path(tempfile.mkdtemp(prefix="codo-work-json-proc-")).resolve()
        self.addCleanup(shutil.rmtree, root, True)
        home = root / "home"
        (home / ".config" / "doma").mkdir(parents=True)
        project = root / "project"
        project.mkdir()
        proc = self.run_codo(project, home)
        self.assertEqual(proc.returncode, 1, proc.stderr)
        self.assertEqual(strict_json(proc.stdout), {"status": "none"})

        work = project / ".doma" / "work"
        work.mkdir(parents=True)
        (work / "stan.json").write_text(json.dumps(state(pid=dead_pid())), encoding="utf-8")
        (work / "kolejka.json").write_text(json.dumps(["update the docs"]), encoding="utf-8")
        proc = self.run_codo(project, home)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = strict_json(proc.stdout)
        self.assertEqual(list(data), FIELDS)
        self.assertEqual((data["status"], data["queue"]), ("interrupted", ["update the docs"]))


if __name__ == "__main__":
    unittest.main()
