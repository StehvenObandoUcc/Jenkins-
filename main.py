from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = "8501"
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


def _require_streamlit():
    try:
        import streamlit as st
    except ModuleNotFoundError as exc:
        message = (
            "Streamlit is not installed.\n"
            "Install the project dependencies with:\n"
            f"  {sys.executable} -m pip install -r requirements.txt\n"
        )
        raise SystemExit(message) from exc
    return st


def _is_streamlit_context() -> bool:
    _require_streamlit()
    try:
        from streamlit.runtime.scriptrunner import get_script_run_ctx

        return get_script_run_ctx() is not None
    except Exception:
        return False


def _launch_streamlit() -> int:
    command = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        str(ROOT_DIR / "main.py"),
        f"--server.address={HOST}",
        f"--server.port={PORT}",
        "--server.headless=true",
        "--browser.gatherUsageStats=false",
    ]
    return subprocess.call(command, cwd=str(ROOT_DIR))


def render_app() -> None:
    st = _require_streamlit()

    from src.ui.dashboard import initialize_app_state, process_pending_action, render_dashboard

    st.set_page_config(
        page_title="Jenkins CI/CD Simulator",
        page_icon=":gear:",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    initialize_app_state()
    process_pending_action()
    render_dashboard()


if _is_streamlit_context():
    render_app()
elif __name__ == "__main__":
    raise SystemExit(_launch_streamlit())
