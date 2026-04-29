"""
Single-command launcher for C-MAPSS RUL Dashboard.

Usage:
    python start.py              → production mode (serves built frontend)
    python start.py --dev        → dev mode (auto-rebuilds frontend first)
    python start.py --build      → rebuild frontend only, then start

Open http://localhost:8000 in your browser.
"""
import subprocess
import sys
import os
import socket
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FRONTEND_DIR = ROOT / "frontend"
DIST_DIR = FRONTEND_DIR / "dist"


def build_frontend():
    """Run npm build for the React frontend."""
    print("\n🔨  Building frontend...")
    result = subprocess.run(
        ["npm", "run", "build"],
        cwd=str(FRONTEND_DIR),
        shell=True,
    )
    if result.returncode != 0:
        print("❌  Frontend build failed!")
        sys.exit(1)
    print("✅  Frontend built → frontend/dist/\n")


def _is_port_free(port: int) -> bool:
    """Return True if localhost:port is available for binding."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind(("0.0.0.0", port))
            return True
        except OSError:
            return False


def _pick_port(preferred_port: int, search_span: int = 20) -> int:
    """Pick the preferred port if free, else the next available one."""
    for p in range(preferred_port, preferred_port + search_span):
        if _is_port_free(p):
            return p
    raise RuntimeError(
        f"No free port found in range {preferred_port}-{preferred_port + search_span - 1}. "
        "Set PORT to a different value and retry."
    )


def start_server():
    """Start the uvicorn server."""
    requested_port = int(os.environ.get("PORT", "8000"))
    port = _pick_port(requested_port)

    if port != requested_port:
        print(f"⚠  Port {requested_port} is already in use. Falling back to {port}.")

    print(f"🚀  Starting dashboard at http://localhost:{port}")
    print(f"📖  API docs at http://localhost:{port}/docs\n")
    try:
        subprocess.run(
            [
                sys.executable, "-m", "uvicorn",
                "backend.main:app",
                "--host", "0.0.0.0",
                "--port", str(port),
            ],
            cwd=str(ROOT),
        )
    except KeyboardInterrupt:
        # User pressed Ctrl+C while waiting on uvicorn process.
        print("\n👋  Launcher interrupted by user.")


if __name__ == "__main__":
    os.chdir(ROOT)

    flags = set(sys.argv[1:])

    # Always build if dist doesn't exist
    if not DIST_DIR.is_dir():
        print("⚠  No frontend build found. Building now...")
        build_frontend()
    elif "--build" in flags or "--dev" in flags:
        build_frontend()

    start_server()
