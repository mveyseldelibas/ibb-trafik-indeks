"""Run canli.py and push the result. Meant for a scheduled task on a machine in Turkey:
IBB's data services drop connections from cloud servers abroad (tested from GitHub Actions, Dec 2026), so this cannot run in CI.
Usage: pythonw besle.py   (log: besle.log, not committed)"""
import subprocess, sys, time
from pathlib import Path

K = Path(__file__).resolve().parent
NOWIN = 0x08000000 if sys.platform == "win32" else 0  # no console windows from a background task
LOG = K / "besle.log"


def run(*cmd):
    r = subprocess.run(cmd, cwd=K, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=NOWIN, timeout=180)
    return r.returncode, (r.stdout + r.stderr).strip()


def log(msg):
    with LOG.open("a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")
    lines = LOG.read_text(encoding="utf-8").splitlines()
    if len(lines) > 2000:
        LOG.write_text("\n".join(lines[-1000:]) + "\n", encoding="utf-8")


rc, out = run(sys.executable.replace("pythonw.exe", "python.exe"), "canli.py")
if rc:
    log("canli.py hata: " + out[-400:]); sys.exit(1)
log(out.splitlines()[-1] if out else "ok")
run("git", "add", "canli.json", "gecmis")
if run("git", "diff", "--cached", "--quiet")[0] == 0:
    sys.exit(0)
run("git", "commit", "-q", "-m", "indeks " + time.strftime("%Y-%m-%d %H:%M"))
for cmd in (("git", "pull", "-q", "--rebase"), ("git", "push", "-q")):
    rc, out = run(*cmd)
    if rc:
        log(" ".join(cmd) + " hata: " + out[-400:]); sys.exit(1)
