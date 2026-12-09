"""Testy nie czytają prawdziwej konfiguracji Codo z tego komputera (#60).

Import tego modułu przed załadowaniem `codo` ustawia HOME i DOMA_CONFIG_DIR na pusty folder tymczasowy,
tak jak robi to CI. Bez tego ścieżki liczone z CONFIG_DIR przy imporcie (settings.json, konta, pamięć
podręczna modeli) wskazywały prawdziwy ~/.config/doma, a test widział model i konta użytkownika.
Raz na proces: kolejne importy niczego nie zmieniają, a procesy potomne dziedziczą te same ścieżki.
"""
import atexit
import os
import shutil
import tempfile

if not os.environ.get("CODO_TESTY_IZOLACJA"):
    _root = tempfile.mkdtemp(prefix="codo-testy-")
    atexit.register(shutil.rmtree, _root, True)
    HOME = os.path.join(_root, "home")
    CONFIG = os.path.join(HOME, ".config", "doma")
    os.makedirs(CONFIG)
    os.environ.update(HOME=HOME, DOMA_CONFIG_DIR=CONFIG, CODO_TESTY_IZOLACJA=_root)
    for _var in ("CODO_OFFLINE", "CODO_ONLINE"):
        os.environ.pop(_var, None)
