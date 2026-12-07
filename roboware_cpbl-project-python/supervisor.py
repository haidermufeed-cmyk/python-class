import os
import sys
import time
import shutil
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON = ROOT / "venv" / "Scripts" / "python.exe"
FLAG = ROOT / ".roboware_shutdown"
URL = "http://127.0.0.1:8000/game.html"
CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)


def wait_for_server(url, timeout=20):
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=0.5):
                return True
        except Exception:
            time.sleep(0.25)
    return False


def open_edge(url):
    candidates = [
        shutil.which("msedge"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
        os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"),
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            subprocess.Popen([candidate, url], creationflags=CREATE_NO_WINDOW,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
    os.startfile(url)


def main():
    if not PYTHON.is_file():
        return
    if not (ROOT / "app.py").is_file() or not (ROOT / "hand_tracking.py").is_file():
        return
    try:
        FLAG.unlink(missing_ok=True)
    except Exception:
        pass

    children = []
    try:
        children.append(subprocess.Popen(
            [str(PYTHON), str(ROOT / "app.py")], cwd=ROOT,
            creationflags=CREATE_NO_WINDOW, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL))
        children.append(subprocess.Popen(
            [str(PYTHON), str(ROOT / "hand_tracking.py")], cwd=ROOT,
            creationflags=CREATE_NO_WINDOW, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL))
        children.append(subprocess.Popen(
            [str(PYTHON), "-m", "http.server", "8000", "--directory", str(ROOT)],
            cwd=ROOT, creationflags=CREATE_NO_WINDOW, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL))

        if wait_for_server("http://127.0.0.1:8000/game.html"):
            open_edge(URL)
        else:
            return

        while not FLAG.exists():
            if any(child.poll() is not None for child in children):
                break
            time.sleep(0.5)
    finally:
        for child in children:
            if child.poll() is None:
                child.terminate()
        deadline = time.time() + 4
        for child in children:
            if child.poll() is None:
                try:
                    child.wait(timeout=max(0.1, deadline-time.time()))
                except subprocess.TimeoutExpired:
                    child.kill()
        try:
            FLAG.unlink(missing_ok=True)
        except Exception:
            pass


if __name__ == "__main__":
    main()
