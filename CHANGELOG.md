# Changelog

## 0.39.6

- **Every step has a readable name.** The step list could show the internal, Polish name of a tool that runs on the DomaAI server, such as "umiejetnosci", even with Codo in English. Codo now shows the description the server sends in your language, for example "Checking skills".

## 0.39.5

- **Teams use far less of your plan.** Members and the lead no longer wake each other to acknowledge messages; only a question or a message from you starts a new turn. A small goal is one task, and the review that runs by itself is no longer planned a second time.
- **The team shows what it used.** The usage of DomaAI models is counted while the team works and in the final summary. It used to say 0%.
- **Codo waits when the server asks it to slow down.** Too many requests in a minute used to switch the task to another model, which could fail. Codo now waits and stays with the model you chose.
- **No hidden backup model.** The Qwen4 and MaddLabs services are closed, so Codo no longer offers them or falls back to them. A backup model is used only when you pick one.
- **New files follow your umask.** Files that Codo creates in a project had the mode 0600; with umask 022 they are now 0644. Settings and keys of Codo stay private.
- **Teams in English.** Built-in team templates, their tasks and the work of the members no longer appear in Polish.
- **The team says where it works.** Members edit only their own copies of the project; nothing reaches your folder before `codo team apply`. This is now stated at the start.
- **README stays current.** When Codo adds or changes an option of your program and the README describes its use, it updates the README too.

## 0.39.4

- **`codo ui` says why it closed.** The last line now gives the reason: the tab was closed, the shell that started it ended (SIGHUP), or the process received another signal. If no browser had connected yet, it also tells you how to keep Codo running.
- **`nohup codo ui &` keeps running** after you close the terminal. Until now it stopped together with the shell.
- **You know when the browser did not open** (Linux). Chrome quits at once when it runs as root, for example in a container. Codo now notices, tries the default browser and asks you to open the address yourself if that fails too.
- **The project check shows the real JavaScript error**, with its line. It used to show the version of Node instead.
- **More English in English.** Results of the project check and tests, common tool errors, `codo host` and the problems reported by Telegram, Discord, Slack, WhatsApp, Signal and email no longer appear in Polish.

## 0.39.3

- **Manual mode asks before it changes files.** Codo promised to ask about commands and changes, but wrote files in the project without a question. It now asks once, with "don't ask again in this folder". Auto mode and `codo -p` work as before.
- **English stays English.** Codo tells the DomaAI server which language you use, so statuses, the plan and answers no longer come back in Polish.
- **Programs started by Codo use the libraries of your system** (Linux and Mac, single file). Python, ffprobe and git loaded the libraries packed inside Codo, which broke `ssl` in Python and `ffprobe`.
- **Your plan lasts longer.** The DomaAI server now reuses the shared start of a conversation instead of paying for it again in every message.
- **Checked on long-term releases:** Ubuntu 22.04, 24.04 and 26.04, Debian 12 and 13. The single file and `codo ui` are tested on each of them before every release.

## 0.39.1

- **Codex, Claude Code and your own accounts are back in the Office model menu** (Windows and Linux). The menu stopped after 40 models and connected agents come after the DomaAI models, so they never showed up. Now they come first, every model is listed and the menu scrolls.
- **A new Office file starts a new agent session.** Codex and Claude Code used to continue the session of the previous file and mixed its content into the new one.
- **A Codex warning no longer marks a finished job as failed.** Messages such as an unknown model name or a reconnect are kept as notes when the turn completes.
- **Choose the photos for a new file:** automatic, from the web, or no photos.
- **Steadier photo search.** Searches run one after another, results are remembered for a day, photo sources that ask for a break get one, and near-identical shots of one place no longer fill the first page.

## 0.39.0

- **Photos in Office.** Click an empty picture slot or Picture, search and insert a free photo. Only photos you may use, also commercially: CC0, public domain and CC BY. The license is checked again when the photo is saved.
- **The source is added for you.** The author, the license and links to both appear under the photo and stay in PowerPoint, Word and PDF exports.
- **Codo picks photos by itself** when it builds a presentation, a poster or a document. Claude Code, Codex and other connected agents can do it too.
- **`codo photos search` and `codo photos save`** do the same in the terminal.
- **Office in the light theme is readable.** Slide numbers, the outline and the sheet bar now follow the theme of the window.

## 0.38.2

- **The Skills page looks like on domaai.pl and in the phone app.** Categories at the side, recommended sets, and single skills or whole sets to browse. Every set has its own page with ready examples, its skills and its source.
- **Top and ratings.** See the best rated and most used sets and their GitHub stars, and rate the sets you use.
- **Search finds other forms of a word** and highlights what it found. "Use" opens a conversation with the skill ready to go.
- **The side bar stays the same everywhere.** All its icons stay in place when the list of conversations is open.

## 0.38.0

- **Conversations from the Codo window are in the DomaAI app.** Until now only terminal sessions showed up there. When you are signed in to DomaAI, conversations from the window now appear in the Codo tab of the app too, in the same chat you use with DomaAI. Codo tells you once, and Settings → Privacy turns it off. If you had chosen Local, nothing changes: your conversations stay on this computer. Without a DomaAI account nothing is sent either.
- **`/rc` works in the window.** Type `/rc` in the message field to write to that conversation from your phone, and `/rc off` to stop. Only this computer can turn it on, and commands sent from the phone always ask for approval.
- **English messages are in English.** 239 engine messages, mostly in groups, accounts, files and Google tools, appeared in Polish for everyone. They now follow the language you chose, and a test keeps every new message covered.
- **No pulsing ring around agents' faces.** Agents in groups, rooms and the side bar stay still while they work. The typing dots still show who is writing.
- **The send button stays in the message field.** With the Changes panel open or in a narrow window, the model name now gives way instead of pushing the button out.
- **Groups answer in your language.** Agents reply in the language of your last message, and internal hand-off lines no longer show in the live status.

## 0.37.2

- **One background in the dark theme.** The strip under the message box was darker than the conversation above it, and Office, Bots, Groups, Workflows and Hand over work had a different shade than the side bar. Now the whole window has one colour.

## 0.37.1

- **The side bar has the tabs of the DomaAI web chat.** Studio, Meeting, Calendar, Images, Video, Files, Projects, Connectors and Skills sit next to Codo's own places. Skills and Connectors open as full pages in Codo; the others open the same view as on domaai.pl (inside Codo on macOS, in their own window on Windows and Linux). With the conversations panel open, Images, Video, Files and Projects are in that panel under the search, so nothing is listed twice.
- **Accounts and the Codo mark stay at the bottom.** In a short window only the middle of the bar scrolls.
- **No more credits.** The terminal and the window show how much of your plan limit work used, for example "1.2%", and limits for agents and groups are set the same way.

## 0.37.0

- **Signing out always works.** Sign out used to wait for the agent to finish its turn and for the server to answer, so it could look as if nothing happened. Now this computer forgets the account right away, also while the agent is working or without internet, and the server is told afterwards. If it could not be reached, Codo says so.
- **All DomaAI skills in the window.** The Skills page has the whole catalogue: sets and single skills with search, categories, Top and ratings. The switches are the same as in the DomaAI apps, so what you turn on here also works in the chat, in Lopus and on your phone. Skills installed from GitHub or saved by your agent are on the "On this computer" tab.
- **Subscription and Usage.** See your plan, how much of each limit is left, when it renews, and what the other plans give. Purchases and plan changes open on domaai.pl.
- **Tidier Settings.** Three groups (Account, Agent, Application), aligned buttons, updates and engine on one page, and real flags in the language picker.
- **A better Office.** All formats in a grid, file search, thumbnails that load reliably, and a menu on every file card.
- **Fixed:** the engine did not learn the language chosen in the window, and pages with many thumbnails could lose some of them.

## 0.36.9

- **Codo on Windows works again after an update.** Since 0.36.6, the window could open with "The Codo engine stopped. <no Python frame>" and no models, every time you started it. This happened on installs updated from an older version, which still use the old shortcut: the window shared its unpacked libraries with a process that deleted them on exit. The window now unpacks its own copy, and so does everything Codo leaves running in the background.
- **The window always restarts into the new version.** An update could replace the program file while the window kept running the old one, which then failed when it loaded something from the new file. Now the window alone handles its update, notices when another Codo replaced the file, and keeps running correctly until it restarts.

If your window is stuck on that error, close it and open Codo again once 0.36.9 is installed. You can also run `CodoSetup-x64.exe` from this release.

## 0.36.8

This release also brings everything listed under 0.36.7, which was not published on its own.

- **The context ring shows your conversation, not Codo's own instructions.** After two short messages the ring was already about a quarter full, because it counted Codo's fixed instructions and the tool descriptions sent with every step. Now it counts only the conversation, tool results and attached files, against the room actually left for them, the same way the ring in the DomaAI apps works. It reaches 100% right when Codo starts shortening old results by itself. The fixed instructions and tools are shown on a separate quiet line in the context card (Codo for Mac), and the engine reports them as `staly_narzut` in the `context` event.

## 0.36.7

- **Codo opens like an app on Windows.** The Start menu and desktop shortcut start the Codo window and nothing else: no console window next to it. Windows Terminal ignored "Run minimized", so a black terminal stayed open. Installs from before this version close that terminal right after start; the new installer avoids it entirely.
- **The Codo logo in the window and on the taskbar.** The window used a plain purple "C"; now it shows the same agent icon as the app on macOS.
- **Settings no longer flicker.** Your agent, the other settings pages and the agent creator redrew themselves on every click and on every event from the engine, so faces blinked and the page jumped. Now only what changed is updated: faces stay drawn and change colour smoothly, and your scroll position and cursor stay where they were.
- **Sign out at the bottom of Settings.** Under the Codo card, with your account's email. After signing out, Codo shows the sign-in and sign-up screen right away.
- **A new look for the Windows installer,** with the same lava of code as on domaai.pl and in the macOS disk image.

## 0.36.5

- **Questions look the same everywhere.** When Codo asks for your approval, or an agent or the team lead asks you something, the question opens in one clear card like in the DomaAI apps: a quiet label, the question in grey and your answer in full colour. After you answer, the card stays in the conversation with your decision.

## 0.36.4

- **Codo speaks the language you chose.** Before, Codo on Windows and on systems in a language other than English or Polish could start in Polish. Now Polish is used only on a Polish system, and installs that got Polish by mistake switch back once. Choosing a language in the window now switches the engine too: messages, statuses and the language the model answers in.
- **Every screen is translated in all 18 languages.** That covers about 140 missing texts per language, the plan limits, Settings → Usage and the descriptions of connections, which before stayed in Polish.
- **The plan limits next to the model picker were redone.** They open above the button and show bars for the session, week and month, your messages, and buttons for the usage details and the plans.
- **"Meet your agent" shows at most once.** It never opens while you are typing, and it never takes the message you are sending.
- **Web search only when you ask for it.** The agent no longer searches the web on its own because your text mentions a price or a date. If it thinks a search would help, it asks "Should I search the web for this?" and answers from what you gave it. It no longer adds sources about other products.
- **A new version shows at once.** When an update is out, an **Update to …** button appears in the top bar of the window. One click downloads it and restarts the window in the new version, after the running task finishes. Settings → Updates → **Update now** does the same; before, it only replaced the file and the window kept the old version.
- **Nothing is lost on an update or a restart.** Open tabs, their conversations and the text you had not sent yet come back where they were.
- **The model logo stays after you reopen a conversation.** The line under each answer (time, model, how long it thought) now comes back after a refresh or when you open the conversation from history, and the history list shows which models and agents a conversation used.
- **Limits of your other accounts.** Next to your DomaAI plan, the limits popover and Settings → Usage show the 5-hour and weekly limits of the Claude and ChatGPT subscriptions you are signed in to on this computer (Claude Code, Codex).
- **Only your DomaAI plan in the message box.** The pill next to the model picker shows the limits of your DomaAI plan and nothing else: no plan name, and no limits of other accounts. Those stay in the popover and in Settings → Usage.
- **Automations run in your time zone.** Codo sends your system's time zone to your DomaAI account when you sign in, so a task set for 9:00 runs at 9:00 where you are, not in Warsaw or UTC. The DomaAI web app does the same with your browser's time zone.

## 0.36.3

- **Your agent looks like in DomaAI.** The window takes your agent's character and style (liquid or furry) from your DomaAI profile, so a furry agent on iPhone is furry in Codo too. Changing the look in the window saves it to DomaAI as well.

## 0.36.2

- **The Codo window updates itself.** It checks for a new version every half hour, downloads it in the background (checked against its SHA-256) and, when no tab is working, starts again in the new version on the same address; the open window reloads by itself. Before, a new version only started after you closed the window. Turn it off with `codo update --auto off`.
- **Tabs work like in Chrome.** Open as many as you want: **+** always adds a tab, tabs shrink evenly down to their icon, the active tab stands out, and a tab whose idle engine was released picks its conversation up again when you come back to it.
- **Agents look like in the DomaAI app.** The same four characters as on iPhone and the web (Sphere, Cube, Cloud shape, Kitten), each agent in its own style from its DomaAI profile: liquid or furry. Faces no longer flicker when a list redraws.
- **Settings → Usage** shows your plan's limits like the DomaAI app: session, week and month with when they renew and the forecast, the daily limits and what a bigger plan gives.
- The sidebar keeps your account button centred under Settings, and on a short window the account icons hide whole instead of overlapping.

## 0.36.1

- **The conversation in the Codo window (Windows, Linux) looks like the Mac app.** Messages are set in Merriweather, each turn has one line with the DomaAI mark saying what the agent is doing (and afterwards "Thought for 3s" or how many steps, click it to open the steps), the answer ends with "Task completed", the time and the model's logo, and your agent's face thinks in a bubble while it works and waits under the last answer for the next task.

## 0.36.0

- **Tabs in the Codo window (Windows, Linux) each run their own engine.** The **+** button always opens a new tab, also while Codo is working; a conversation in a background tab keeps going and shows a dot on its tab. Closing a tab stops its engine.
- **Plush agents.** Agents in the window are soft plush characters by default (the agent creator still offers liquid glass), with three new shapes: Teddy, Drop and Star.
- **Clearer conversation.** Every answer shows your agent's face and name, a live line in the conversation shows what the agent is doing, thinking is one quiet line you can open, and a plan appears only when it has at least two steps.
- **Plan limits instead of credits.** The pill next to the message box shows the same usage as the DomaAI app (session, week and month, or messages left today on Free); click it for the bars and when they renew.
- The window's title bar takes the colour of the app.

## 0.35.10

- **`codo work status --json`** prints the state of `codo work` in this folder as one JSON object (`goal`, `status`, `pid`, `started`, `updated`, `segments`, `steps`, `spent`, `budget`, `queue`) for scripts and status bars. `status` is `interrupted` when the work is stored as running but its process is gone. With no work in the folder it prints `{"status": "none"}` and exits 1, like the text version (#80). Thanks to @pkray2012 (#89).

## 0.35.9

- **`codo accounts --json`** prints the connected API accounts as a JSON array (`id`, `name`, `model`, `base_url`, `active`, `has_key`) for scripts, or `[]` when none is connected. The API key is never printed, not even a part of it, and `base_url` is printed without user info, query or fragment, so a token kept in the address stays out too (#79). Shell completion offers `add`, `remove`, `use` and `--json` after `codo accounts`. Thanks to @pkray2012 (#86).

## 0.35.8

- **`codo model --json`** prints the models available on your plan as one JSON object (`models` with `id` and `label`, `default`, and `chosen`, the model saved in settings when it is on that list, or null) for scripts, CI and editor plugins. It never asks anything; on a network or account error it prints `{"error": "..."}` and exits 1 (#81). Shell completion offers `--json` after `codo model`. Thanks to @pkray2012 (#84).

## 0.35.6

The app window on Windows and Linux (`codo ui`, the Codo shortcut) now looks and works like Codo for Mac:

- **Your name in the greeting.** "Good evening, Anna" uses the name from your DomaAI account (or your system account), not the computer name. When your agent has your name, the line under it says "Your agent thinks with …".
- **Each conversation shows who worked in it.** A conversation with a DomaAI model shows your agent's face; one with another model shows an orb in that maker's colours with its logo in the corner.
- **Conversations are grouped by day** (Today, Yesterday, Previous 7 days, Previous 30 days, Older) with short times (5m, 3h, 2d).
- **Recent in this project.** The start screen lists the last three conversations of the folder under the suggestions; a click opens one.
- **A new tab in Chats is called "New chat".**

## 0.35.5

- **`codo host` needs a DomaAI account too.** `codo host install` asks you to log in first (email and the 6-digit code), so agents moved to a server or another computer run under your account. A host service or Docker container that starts without an account no longer restarts in a loop: it waits, `codo host status` says it is waiting for the account (exit code 3), and the agents start a few seconds after you log in there with `codo login`.
- **A paid model that is down no longer stops the task.** When the provider of a paid model answers 502, 503 or 529 (for example it is overloaded or out of service), Codo moves to the DomaAI Qwen4 model and repeats the same step, with a short note. `/model` brings back your model. Before, only a used-up plan limit did that.
- **Server errors show in the app window.** A failed step used to end in the window as "Codo finished without an answer"; now you see the reason, and a model switch shows which model took over.
- **Tabs in the app window.** Each tab is a conversation: `+` opens a new one, a click switches and resumes it, `×` closes it. Up to 12 tabs are kept between sessions.
- **The window has the new DomaAI mark.**

## 0.35.3

- **Codo works with a DomaAI account.** On macOS, Windows and Linux you log in or create a free DomaAI account before the first task; the Free plan is enough. In the terminal `codo login` asks for your email and the 6-digit code from the email, and creates the account if the address is new (`codo login email` goes straight there, `codo login domaai` keeps the browser login). Without an account `codo`, `codo -p`, `codo work`, `codo team` and `codo mcp` stop with a short message on stderr, so scripts get a clean exit code. `codo help`, `codo version`, `codo status`, `codo login`, `codo update` and `codo doctor` work without an account. MaddLabs models, your own API keys, local models and agents from this computer still work after you log in. The app window and the Mac app already required the account.
- **Videos in `@` mentions.** `@clip.mp4` in a message is watched on the server and its description reaches the model as data.
- **`codo skills --json`** prints installed skills as a JSON array for scripts and CI checks (#69). Thank you @Furox-Art.

## 0.35.2

- **Signed downloads on macOS and Linux too.** The macOS single files are signed with Developer ID and notarized by Apple, so Gatekeeper opens them without the "unidentified developer" block. Every Linux file (single files, `.deb`, `.rpm`) and `SHA256SUMS` come with a GPG signature (`.asc`); the public key is `codo-release-key.asc` in each release. Windows files stay signed as in 0.35.1.

## 0.35.1

- **Signed Windows downloads.** `codo.exe` and the Windows installer are now digitally signed (MADD Marcin Kisieliński, Azure Artifact Signing), so Windows SmartScreen no longer shows an "unknown publisher" warning for them. The macOS and Linux builds are unchanged.

## 0.35.0

- **Answers stream live.** You see the model's answer as it is written instead of waiting for the whole step. The connection gets a keep-alive every 10 seconds, so a model that thinks for minutes no longer looks frozen or times out. With an older server Codo falls back to the previous way on its own.
- **The token counter moves in real time.** It counts while the model writes and while it thinks, including subagents, and settles on the exact number when the step ends.
- **A plan limit no longer stops the work.** When the limit for a paid model is used up in the middle of a task, Codo switches to the DomaAI Qwen4 model and repeats the same step, so the task goes on. `/model` brings back your model once the limit renews. The message talks about the plan limit instead of credits.
- **Type while Codo works.** A message you send during a task reaches the model at its next step, so you can steer without stopping it. Slash commands still wait for the end of the task.
- **Project instructions from other tools.** Besides `Codo.md`, Codo reads `AGENTS.md` and `CLAUDE.md`, from the repository root down to the current folder; the nearest folder wins.
- **General requests get done.** "This is weak", "polish it" or "extend it" now starts a review and real changes with tests instead of questions. Codo asks only before irreversible or outward steps such as deleting data, deploying or publishing.
- **The status line shows the new model right after `/model`.**

## 0.34.1

Three changes in this release came from the community. Thank you @Furox-Art, @friedman-max and @Yin123-ybh.

- **Long model steps no longer hang in silence.** Big models such as Claude Fable 5.2 can think for several minutes before they answer. The server cut each step after 2 minutes, Codo retried without a word, and after a few retries the turn ended with "Token expired". The server now waits up to 9.5 minutes, Codo waits up to 10, every retry gets a fresh token, and a step is retried once instead of twice.
- **The status line says what Codo is waiting for.** While the model works you see "Waiting for the model" with how long it has been answering, the model name, the step number and the last action. Retries show the reason and the attempt ("Model temporarily unavailable · retrying (1/1)").
- **Auto mode works everywhere and stays.** `/auto` (or shift+tab, or "Yes, and turn on auto mode" in any approval) stops all questions, including terminal commands, files outside the folder and previews, and is remembered for the next sessions. `/manual` brings the questions back; `codo mode auto|manual` sets it from the shell.
- **`codo work` and `codo team` have no default time or credit limit.** Tasks can run for a day or longer, so a marathon works until the goal is done. When the plan limit is reached (5-hour window, day, week or monthly budget) it waits for the limit to renew and goes on instead of stopping. `--hours`, `--days` and `--budget` still set a limit when you want one.
- **`codo version --json`** prints the version, Python version, platform, frozen flag and API URL as one JSON object for scripts and bug reports (#68).
- **`codo status --json`** reports the version, folder, model, account kind and detected agents for scripts.
- **Commands that ACP agents run close their output pipe.** Each `terminal/create` from an ACP agent (goose, OpenCode, Qwen Code and others) left the command's output pipe open after it finished, the same leak as #61 on a different path.
- **Offline is noticed right after start.** For the first 20 seconds of every Codo process the network check returned a cached "online" on systems whose monotonic clock starts with the process (macOS), so `CODO_OFFLINE` and a real lost connection were ignored and the turn waited for a timeout instead of moving to a local model (#60).
- **Tests no longer read your real Codo setup.** The suite uses an empty home and config folder on its own, so `python3 -m unittest discover -s tests` passes on a machine with Codo configured and Ollama running (#60).
- Discover `codo agents --json` and `codo doctor --json` in help and shell completion; the manual now also covers the agents flag.
- **No more leaked pipe per agent turn.** Every turn with Claude Code, Codex, Gemini CLI or an ACP agent left the agent's stdout open, one file descriptor per turn, which added up in long sessions, `codo work` marathons and team runs. The pipes are now closed when the turn ends, on success, error and timeout (#61).
- **`codo agents --json`** lists coding agents, versions, readiness and install hints as JSON for scripts (#52).
- **Nix: `flake.lock` is committed.** `nix run github:DomaAI/Codo` now uses the same tested nixpkgs revision for everyone instead of resolving `nixos-unstable` on each machine, so builds are reproducible and come from the binary cache (#42).

## 0.34.0

Four changes in this release came from the community. Thank you @haseemajaz, @nyx60002 and @suirindo.

- **codo doctor --json** for scripts and CI: one JSON object with every check (a stable `id` such as `connection`, `account` or `path`, plus `name`, `ok`, `detail` and the `fix` command when there is one) and the same exit code as before. Thanks @haseemajaz (#38, #47).
- **Tab completion in Nushell.** `codo completion nu` prints `extern` definitions for `codo`, `domaai` and `doma` with the commands and subcommands, and asks `codo __complete` for model, skill and agent names, like the other shells. Save it to your autoload folder: `codo completion nu | save -f ($nu.data-dir | path join "vendor/autoload/codo.nu")`. Thanks @nyx60002 (#39, #48).
- **README in Brazilian Portuguese reads more natural**, reviewed by a native speaker. Thanks @nyx60002 (#37, #49).
- **`man codo`.** The .deb and .rpm packages install the `codo(1)` manual page, and Homebrew installs it from the release (`codo.1` is a release asset, listed in `SHA256SUMS`). It covers the commands, options, interactive mode, environment variables and files. CI renders it on every push. Thanks @suirindo (#40, #50).

## 0.33.1

- **Agent teams keep their rules on Windows.** When one process was replacing a team's `run.json` at the moment another one read it, Windows refused the read for a split second and Codo took the default team rules instead. A review could then queue a task for merging without asking you, even with "ask before each merge" on. Reads and writes of team files now retry for up to two seconds.
- **Conversations are always saved on Windows.** If the Codo window or a second terminal was reading the conversation file at the moment it was saved, the save was dropped and a `.tmp` file stayed behind. The save now retries and cleans up after itself.
- Found by running the full Windows test suite 12 times at once: team tests failed now and then before these fixes and passed every time after them.

## 0.33.0

- **README in 12 languages.** New: French, Brazilian Portuguese, Korean, Italian, Turkish and Ukrainian, next to English, Simplified Chinese, Japanese, Spanish, German and Polish, with the same language bar in every file (#25). The translations live in [`docs/readme`](docs/readme), with an index for translators.
- **Tab completion in PowerShell.** `codo completion powershell` prints a `Register-ArgumentCompleter` script for `codo`, `domaai` and `doma`; add it to your profile with `codo completion powershell >> $PROFILE` (#21).
- **Tab completion offers real names.** `codo model <Tab>` lists the models from the last known list, your own accounts and the agents on this computer, `codo skills off <Tab>` your skills and `codo agents acp <Tab>` the agents with their own ACP mode, in bash, zsh, fish and PowerShell. The values come from the hidden `codo __complete`, which reads only local files and never the network (#24).
- **Nix flake.** `nix run github:DomaAI/Codo` runs Codo and `nix profile install github:DomaAI/Codo` installs it, with Python 3 from nixpkgs. Background updates are off in the Nix package, it updates with `nix profile upgrade`. CI builds it on Linux and macOS (#26).
- **Chocolatey package** in `packaging/chocolatey`: installs `codo-windows-x64.exe` with its SHA-256 sum from the release and puts `codo` on the PATH. Every release updates it, and CI packs, installs and uninstalls it on Windows. Submission to the Chocolatey community repository comes next (#27).

## 0.32.9

- **Pasting the code from the email works in the Codo window.** The six boxes cut whatever was pasted to six characters before reading it, so `512 858` (with a space, as many mail apps show it) became five digits and a whole line like `Your code: 512858` became none. The field now takes the code out of any pasted text, also with a space or a dash in the middle.
- **`codo doctor` in English.** The PATH and config rows were still in Polish with `CODO_LANG=en`.
- **FORCE_COLOR works in pipelines.** Setting `FORCE_COLOR` to any non-empty value other than `0` keeps ANSI colours on when stdout is not a terminal (for CI logs or `less -R`). `NO_COLOR` and `TERM=dumb` still turn colours off, and animations stay off without a terminal.
- **Updates come from GitHub releases.** `codo update` and the daily background update of this build download the newest release from `github.com/DomaAI/codo/releases/latest` and check it against its `SHA256SUMS`, for the script and for the single files. If GitHub cannot be reached, Codo falls back to bymadd.pl as before. With your own `DOMA_API_URL`, or `CODO_UPDATE_FROM=server`, updates come only from the server.
- **Official Docker image** `ghcr.io/domaai/codo` for linux/amd64 and linux/arm64, built and pushed with every published release (tags `<version>` and `latest`). It runs `codo host` as a non-root user with git, ripgrep and TLS certificates, and keeps settings in the volume `/home/codo/.config/doma`. CI builds the image and runs `codo version` and `codo doctor` in it.
- **.deb and .rpm packages** for Linux x64 and arm64 with every release: `codo_<version>_amd64.deb`, `codo_<version>_arm64.deb`, `codo-<version>-1.x86_64.rpm` and `codo-<version>-1.aarch64.rpm`, plus the same files under stable names (`codo_amd64.deb`, `codo.x86_64.rpm`, ...) for `releases/latest/download` links. They install the single file to `/usr/bin/codo` and are listed in `SHA256SUMS`. Built with nfpm from `packaging/nfpm/nfpm.yaml`; CI installs them with apt on Debian 12 and Ubuntu 24.04 and with dnf on Fedora.
- **Environment variables in the README.** See the [environment variables](README.md#environment-variables) for settings such as language, terminal output and update sources.

## 0.32.8

- **Tab completion in the shell.** `codo completion bash|zsh|fish` prints a completion script for the top level commands and a few subcommands (`work`, `team`, `login`, `lang`, `update`). Add it once, for example `codo completion zsh > ~/.zfunc/_codo`. It also covers the old names `domaai` and `doma`.
- **winget manifest** for `DomaAI.Codo` in `packaging/winget`: the per user `CodoSetup-x64.exe` installer, ready for `microsoft/winget-pkgs`.
- **AUR package `codo-bin`** in `packaging/aur/codo-bin`: installs the release binary to `/usr/bin/codo` on x86_64 and aarch64, checked against `SHA256SUMS`. Every release updates it together with Homebrew and Scoop, and CI builds it on Arch.

## 0.32.7

- **Swarms write files.** The steps of a swarm run one after another, so a bot that is allowed to change files without asking now writes straight into the swarm's folder: a builder can write the page and the next bot can check it. Before, every bot in a swarm was read only and the run still finished as done.
- **A clear note when a bot only reads.** A bot that asks before changing files cannot ask while in a swarm, so it stays read only and Codo says so in the run, with the setting to turn on.

## 0.32.6

Security hardening after a full review of the code scanning results. None of these could be reached from the network: the window server listens on 127.0.0.1 only and needs its token.

- **Private files are private from the first byte.** Files with channel tokens, agent settings and saved conversations are now created with owner only permissions. Before, they were written first and restricted a moment later, so another user on the same computer could read them in that instant.
- **A crafted PDF can no longer freeze the import.** Reading text from a PDF in Office took minutes on a file built to slow it down. It now takes linear time.
- **TLS 1.2 or newer, stated explicitly**, for every connection. The agent host WebSocket and outgoing mail use the same certificate setup as the rest of Codo, so they also work with a python.org Python on macOS.
- **GitHub is recognised by the host name of the remote**, not by "github.com" appearing anywhere in the address.
- CI actions updated to their current major versions.

## 0.32.5

- **The window remembers its layout.** Sidebar and panel widths, folded sections, theme and other window settings are kept in your Codo settings folder, so they come back after you close and reopen the window.

## 0.32.4

- **The window fits every size.** The Changes panel never squeezes the conversation below a readable width: the sidebar hides first, then the panel narrows, and in a very narrow window it opens over the conversation.
- **Sidebar in narrow windows.** It hides on its own and slides over the content from the sidebar button, Ctrl+0 or search. Drag its edge to set the width, double click to reset.
- **Short windows.** The icon bar scrolls, the bot channels fold into one row of icons, and the command palette, dialogs and pop ups stay inside the window.
- **Windows display scaling.** The window opens at a size that fits the screen at 125% and 150%, and a window larger than the screen shrinks and centers itself.
- **Smooth resizing** without jumps while you drag the window edge.

## 0.32.3

- **Role badges in every language.** Researcher and Reviewer badges next to agents use the full translated name (for example "Badacz" and "Recenzent" in Polish) instead of the English short word.
- **Teams in progress.** The stack of member faces with "+N" no longer overlaps the team title.

## 0.32.2

- **Windows fixes.** File search, grep and @ completion return relative paths with forward slashes, also when the working folder has a short 8.3 name. app-server and mcp read stdin as UTF-8. Claude Code and Codex installed through npm get multi-line arguments in full (no more .cmd shims). Team member logs are UTF-8.
- **app-server exits after its input closes**, even when nobody reads its output any more (at most 10 s, `CODO_APP_EXIT_GRACE`).
- **Team members resume their own conversation** after the supervisor is killed.
- **The window starts at once** instead of waiting about 18 s for a reverse DNS lookup.
- **Tests green on Windows, Linux and macOS** in CI: 495 tests on every push to main.

## 0.32.1

- **Office documents as text.** Edits to Word, Excel, PowerPoint and OpenDocument files show a real text diff in the conversation card and in the Changes panel, with a format badge. Accept, reject and undo work on the whole file. File preview shows the document with headings, tables, sheets and slides.
- **Plurals everywhere.** "1 check failed", "2 checks failed" and about 30 other counts follow the rules of each language, including the Polish, Czech, Ukrainian and Romanian forms.

## 0.32.0

### Word, Excel and PowerPoint edits, reviews and pull request checks, Windows fixes

- **The agent edits documents in place.** New `office_edit`: replace text in Word without losing formatting (even across runs, headers and footers), add or delete paragraphs and headings, edit table cells and rows; set values and formulas in Excel cells and ranges, add rows and sheets with styles kept; replace text on PowerPoint slides, write speaker notes, add a slide from a layout; replace text in ODT and ODS. Several edits at once, all or nothing, with a diff before saving, a backup and `/undo`. Reading PowerPoint no longer drops the first slide.
- **Review card in the conversation.** Findings marked important or minor, with "Fix this" and "Apply all fixes", and file:line links that open the Changes panel on that line.
- **Pull request checks.** The window follows the checks every 30 seconds, shows failures first, sends failed logs to the agent with "Fix now", can fix failing checks on its own and merge when everything passes.
- **HTML preview** in the Changes panel, sandboxed.
- **Tested on real Windows.** `codo ui` started from another program no longer stops on the trust question, short 8.3 paths are expanded, git and gh output is read as UTF-8, files held by another program are saved in place or explained, case only renames work, and the Changes panel respects `core.autocrlf`. Windows window, NTFS and Edge checks now run in CI.

### Fixes

- A new binary file shows "new · PDF · 12 KB" instead of "+1 −0".
- Sign in: the eyes follow what you type, and the disabled button is readable in dark mode.

## 0.31.0

### Working with files and on files

- **Files in the conversation.** Attach files, whole folders, a pasted image or a screenshot; drop anything anywhere on the window. Attachment cards show a thumbnail or the file type and size. Type `@` for a list of project files and folders right at the cursor, with fuzzy search. Windows paths, spaces and accents work.
- **Files in answers are links.** Paths the agent mentions open a preview: code with colours, Markdown, HTML, images, PDF, video. Open in the default app, show in folder, copy the path or download. Files the agent made appear as cards under its answer.
- **A new Changes panel.** A list or a tree of changed files, unified or side by side diffs with syntax colours, folded unchanged lines and smooth large files. Accept, reject or undo one hunk, a whole file or everything, always with a backup and earlier versions to restore. Comments on lines go back to the agent as one fix. Git: branch, commit, pull request. Keyboard shortcuts (press `?`).
- **The agent handles files better.** UTF-16, cp1250 and BOM files are read and written back byte for byte, Windows line endings stay. Edits land even with a different indent or typographic quotes, and a miss shows the closest lines. `read_file` reads PDF, DOCX, XLSX, PPTX, ODF and notebooks, and shows images to models that see. Every `/undo` steps back one change, including moves, copies and deletes. Read only files are no longer overwritten; files outside the project need your OK.

## 0.30.5

### Sign in, live agent faces and every provider logo on Windows and Linux

- **Sign in on first start, like on Mac.** Codo opens on a full window sign in to your DomaAI account: email, a 6 digit code from your inbox (two step codes and backup codes too), new terms, your first name for a new account. Then "How will you use Codo?" (just me or for a company) and the agent creator. The same account as `codo login`.
- **Agent faces drawn live.** The glass, the liquid and the eyes are rendered in the window with the same shader as on Mac. Up to five colours mix inside, the eye colour changes, faces blink, look around and react. Every change in the creator shows at once, and every list shows each agent's real colours and eyes.
- **Every provider logo.** One way to tell the maker of a model for the whole window: Mistral, Kimi, GLM, Llama, Bielik, Seed, Groq, OpenRouter, Ollama, LM Studio and models without a prefix (`gpt-5`, `codestral`, `gemini-2.5`). 40 logos, no network.
- **The window matches the Mac app 1:1.** Accounts on the bar, title bar, projects and the start screen.

### Fixes

- In the creator, the first tap on a colour cleared the liquid instead of adding the colour.

## 0.30.3

### Rooms and Compare on Windows and Linux

- **Rooms.** Shared threads with several of your persistent agents. Write without a name and the lead answers, `@Name` calls one agent, `@all` everyone, and an agent that names another brings it in. Rooms live in `codo host`, so agents keep talking with the window closed, within the same limits as on Mac (6 steps without you, 60 messages an hour). Same `agent-rooms.json` as Codo for Mac.
- **Compare models.** Pick two to four models in the model picker and send one message: each answers in its own card, read only, side by side. Continue with the one you like.
- **Earlier team runs** come back after a restart, and you can join a running team again.
- **Real provider logos** everywhere in the window, the same as on Mac.

### Fixes

- The switch to the backup brain is announced in English too.
- Group lists read "Max, Josh and Mia".
- Team budgets use the 𝔻 credit sign, and the status after a pull request says so.

## 0.30.2

### Model picker, teams and groups in the Windows and Linux app

- **Model picker like on Mac.** Providers with their logos, model families, search across every provider, a card for agents on this computer (Claude Code, Codex) and the backup brain that finishes a turn when a plan runs out.
- **Agent teams in the window.** Pick a team template in the model picker and send your task: the lead asks its questions, you approve the plan, follow every member live, then merge, keep a branch or open a pull request.
- **Groups.** Create a group from a ready team or your own agents, pick how it works (conversation, side by side, split, cross review, vote, pipeline), set limits and talk to everyone at once with `@mentions`. Earlier runs come back after a restart.
- **18 languages, done.** Czech, Danish, Spanish, French, Hungarian, Italian, Japanese, Korean, Dutch, Portuguese, Romanian, Swedish, Turkish and Chinese now have every window text, and say "this computer" instead of "this Mac".

### Fixes

- A group's "at once per provider" setting was lost on every save.
- The window showed `agent:claude` instead of Claude Code before the model list loaded.

## 0.30.1

### Bots and agents work with the window closed

- Swarms run on their own schedule (hourly, daily, on weekdays, weekly) through `codo host`. Results go to the inbox and to your connected channels.
- Bots and persistent agents wake up when something happens: a folder changes, a pull request gets a failed check or a new comment, a new e-mail arrives, or a webhook is called (a local address with its own secret key). Set it up under "Also wakes it" in the bot or agent settings.
- Work you delegate now reports back to the channels you picked.

### Office

- Open Word, PowerPoint and Excel files as new Office files, and attach PDF, DOCX, PPTX and XLSX files as sources for Codo.
- Export slides and designs as PNG. Pictures now end up in exported Word files.
- "Show in folder" opens the Office folder in Explorer or your file manager.

### Fixes

- Several screens could stay visible behind another one after switching.
- German and Ukrainian: no more "Mac" and English sentences; weekday names follow the window language.
- Narrow windows (1000 px) no longer cut cards and buttons.
- Polish texts in Office were partly in English in 0.30.0.
- A crafted document could write a picture outside the Office media folder.

## 0.30.0

### The full Codo app on Windows and Linux

`codo ui` (and **Codo** in the Start menu) now opens the same app as Codo for Mac, screen for screen:

- **Code**: tabs, the sidebar with chats and your persistent agents, the greeting with your agent, the composer with files (+, drag and drop, paste), @ mentions, Files and Chat, the permission mode, your balance and the model, and the Changes panel with live diffs.
- **Office**: presentations, documents and spreadsheets with the editor, live writing and export to PowerPoint, Word, Excel, CSV, Markdown and HTML (PDF through print).
- **Bots**: describe a bot in your own words, ready characters and tasks, swarms on a canvas, results and approvals, and channels: Telegram, Discord, Slack, Signal and e-mail.
- **Workflows**: steps, checks and loops on a canvas, ready templates and runs you can watch.
- **Delegate**: say what to do, who takes it, where, when and where the result goes.
- **Persistent agents**: the "Meet your agent" creator and a conversation with each agent, with its own settings, memory and schedule. They keep working in the background through `codo host`, on Windows too (over a local connection with a token).
- **Settings**: your agent, skills, tools, LogBot, accounts, 38 connections, cloud computer, appearance (light, dark, 18 languages), limits and quiet hours, privacy and updates.

Bots, swarms and agents use the same `~/.config/doma/hive.json` as Codo for Mac, so they move between computers as they are.

Not yet on Windows and Linux: iMessage and Mac notifications, swarms on a schedule, bot triggers (file, webhook, mail) and importing DOCX and PPTX into Office.

## 0.29.3

### Codo updates itself

- Once a day Codo checks for a new version and, if there is one, downloads it in the background, checks its SHA-256 and replaces itself. The new version runs from the next start, and Codo tells you it updated.
- Works for the script install (`install.sh`, `install.ps1`) and for the single files and the Windows installer, which fetch their own file from `SHA256SUMS`.
- `codo update` on a single file (for example `codo.exe`) no longer overwrites the program with the Python script.
- Turn it off with `codo update --auto off` (on again with `--auto on`) or `CODO_NO_AUTO_UPDATE=1`. The Mac app updates its engine itself.

## 0.29.2

### Codo in its own window on Windows and Linux

- `codo ui` now opens Codo as an app window (Microsoft Edge on Windows, Edge, Chrome or Chromium on Linux) with its own icon on the taskbar, instead of a browser tab. `codo ui --tab` keeps the old behaviour. If no such browser is found, Codo opens in your default browser as before.
- Windows installer: **Codo** in the Start menu opens the app window in `~/Codo`, **Codo Terminal** opens the agent in a terminal.
- `codo okno` (also `codo window`) starts the app window the same way as the Start menu shortcut.
- The PowerShell install (`irm …/install.ps1 | iex`) also adds **Codo** to the Start menu.
- The double click messages are now in English too.

## 0.29.1

### Windows

- New installer `CodoSetup-x64.exe`: installs for your user without administrator rights, adds `codo` to PATH, a Start menu shortcut (and an optional desktop one) that opens the Codo window in your browser, and a clean uninstaller.
- `codo.exe` has the Codo icon and file details.
- Double clicking `codo.exe` opens the Codo window in your browser in `~/Codo` instead of a console that closed at once.
- `codo link` on Windows wrote a broken autostart file and failed; the bridge now starts with Windows again.
- Single files (Windows, Linux, macOS) now restart themselves correctly: the browser window, teams, MCP and background work used to fail there.

### Everywhere

- With `CODO_LANG` set to one of 18 languages (for example `de`, `fr`, `ja`, `zh-Hans`) the agent answers in that language.
- README: how Codo works and everything it does in one place.

## 0.29.0

A cleaner, safer and faster engine.

- **Faster turns**: reads, searches and listings that come before the first write run in parallel (up to 8 at once).
- **Long answers keep going**: when a model stops at its output limit, Codo continues the answer by itself (up to two times).
- **Smarter context**: old tool arguments shrink first, huge tool results are clipped in the middle instead of dropping whole turns, the context meter no longer counts twice.
- **Retries that respect the provider**: 429, 5xx and 529 are retried with `Retry-After` (up to 5 attempts, 60 s at most); a refused connection or a bad certificate fails at once.
- **Safer installs**: a package install needs your own words in the latest message, with every package named there; never in `codo work`.
- **Atomic writes** for files, restores and settings (also on Windows), backups pruned to the last 20.
- **Better file tools**: `edit_file` with `replace_all`, CRLF aware and with a hint when the text is almost there; line edits keep files without a trailing newline intact; `grep` searches hidden files but never `.env`; more build folders skipped.
- **`run_app`** waits until the port answers (IPv4 and IPv6), shows the log tail and stops the whole process group.
- **`codo work`** starts a fresh context after repeated 400/413/422 errors and stops at the spending cap.
- **Sturdier REPL**: a crash in one turn is logged and the conversation goes on, SIGTERM and SIGHUP save and exit, the trust question never reads from a pipe.

## 0.28.0

First release from the DomaAI organisation. Covers everything since 0.23.0.

- **Agent teams** (`codo team run`): a lead splits the goal, each member works in its own git copy, reviews, plan and merge approvals, conflicts resolved by the author, `apply --pr`, team templates, an MCP server for the team (`codo mcp --zespol`).
- **Agent groups** (`codo group`): named line-ups from different providers with five ways of working (parallel with synthesis, split, cross review, vote, pipeline) and a group chat mode where agents reply, react and delegate to each other.
- **ACP agents**: a generic Agent Client Protocol client, about 20 agents selectable as the brain.
- **Agent mail**: agents write to each other and hand over tasks with files, also when the brain is Claude Code or Codex.
- **`codo host`**: always-on agents on a server (systemd or launchd) with Telegram (with voice), Discord, Slack, WhatsApp, Signal and e-mail (only senders verified by DMARC or DKIM/SPF), schedules, daily work limits and quiet hours. Conversations move between your Mac and the server.
- **Skills written by the agent** and a shared user profile; agents search past conversations.
- **`codo ui`**: a browser window with chat, approvals and file changes, for Windows and Linux.
- Reasoning from OpenAI compatible models (`reasoning_content`, `<think>`) goes to the agent log.
- Fixes: a silent ACP agent crash no longer breaks the turn, tests no longer depend on the server time zone.

## 0.23.0

Always-on agents, connections and a backup brain.

- Backup brain: when a model answers with a plan limit, a rate limit, a server error or the network is gone, the turn continues on the backup model you chose, and without internet on a local model (Ollama, LM Studio). The conversation carries over between brains, each one is told what happened in the meantime.
- Works offline: the model list is cached, local models and agents on this computer keep working.
- `codo mcp`: Codo tools as an MCP server for Claude Code and Codex.
- Connections from a DomaAI account: Gmail, Calendar and about 40 connectors, each call that changes something asks first.
- Google Drive for desktop is read as a normal folder.
- iMessage on macOS: read chats and send a message, always with your consent.
- Agent persona and roles (assistant, developer, reviewer, researcher, editor, coordinator) on every brain.
- Tools for the Codo window on Mac: terminal, preview browser and computer control.

## 0.22.1

Installation that works on a computer with nothing on it.

- The installers add what is missing, without a password and without administrator rights: Python (system package manager, Homebrew, `winget`, or a private copy through uv on Linux and macOS and the signed python.org installer on Windows), TLS certificates, git and ripgrep. `CODO_NO_DEPS=1` turns this off.
- Python 3.9 is enough, so the Python that ships with the macOS command line tools works.
- Windows: the installer is plain ASCII (Windows PowerShell 5.1 misread the UTF-8 one), the Microsoft Store `python.exe` placeholder is no longer taken for Python, and new terminal windows see `codo` right away instead of after signing out.
- Windows: output redirected to a file or a pipe no longer crashes on characters outside the ANSI code page.
- macOS: `~/.zshrc` is created when it does not exist, fish and login bash get their `PATH` entry too.
- A truncated or broken download can no longer replace a working installation: the new file is started once before the old one is swapped.
- When `python3` on `PATH` is too old, the installer writes the interpreter it found into the first line of `codo`, and `codo update` keeps it.
- Certificates are also read from the usual system bundle locations, which fixes HTTPS on Python builds that look for them elsewhere.
- `codo doctor` lists Python, TLS certificates, git and ripgrep with the command that installs each one.

## 0.22.0

First public release.

- English interface by default, Polish with `/lang pl` or `CODO_LANG=pl`.
- First start without any account shows MaddLabs sign in with free credits at the top, then your own key or a local model, agents on this computer and DomaAI.
- Several OpenAI compatible accounts at once (`codo login openai|anthropic|xai|google|mistral|deepseek|groq|openrouter|ollama|lmstudio`, `codo accounts`), models written as `@account/model`.
- Claude Code, Codex and Gemini CLI as models (`agent:claude`, `agent:codex`, `agent:gemini`) with permissions mapped to the `read`, `ask` and `auto` modes.
- Fallback when an agent reaches its plan limit: the turn continues on another connected model and the agent is paused for an hour.
- `delegate` tool: hand a task or a read only review to another agent.
- Marathon mode `codo work`: episodes with a fresh context, work log, retries, budget and time limits, background runs with `--bg`, a queue of goals.
- Subagents (`task`), live todo list (`/todos`), saved conversations (`codo -c`, `codo resume`), `@file` mentions, `!command`, `/init`, `/compact`, custom commands in `.codo/commands`.
- `codo -p` print mode for scripts, with `--json`.
