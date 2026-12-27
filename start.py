"""Start the practice dashboard:  python start.py [profile-name]"""
import os
import shutil
import socket
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))
import workspace  # noqa: E402


def choose():
    names, last = workspace.existing(), workspace.current()
    print("Profiles: " + (", ".join(names) if names else "none yet"))
    prompt = f"Your name [{last}]: " if last else "Your name: "
    return input(prompt).strip() or last


def main():
    if sys.version_info < (3, 9):
        sys.exit("Python 3.9 or newer is required.")
    try:
        import flask, psycopg2  # noqa: F401,E401
    except ImportError as error:
        sys.exit(f"Missing package '{error.name}'. Run:  python -m pip install -r requirements.txt")
    with socket.socket() as probe:
        if probe.connect_ex(("127.0.0.1", 5055)) == 0:
            sys.exit("A dashboard is already running on port 5055. Stop it first (Ctrl+C in its terminal).")
    try:
        name = workspace.clean_name(sys.argv[1] if len(sys.argv) > 1 else choose())
    except ValueError as error:
        sys.exit(str(error))
    home = workspace.open_profile(name)
    if not shutil.which("docker") or subprocess.run(["docker", "info"], capture_output=True).returncode:
        print("Note: Docker is not running. DSA problems work; SQL and PySpark need Docker Desktop.")
    print(f"Profile '{name}': your files are in {home}")
    print("Dashboard: http://127.0.0.1:5055  (Ctrl+C to stop)")
    try:
        subprocess.run([sys.executable, str(workspace.ROOT / "dashboard" / "app.py")], env=dict(os.environ, DE_PROFILE=name))
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
