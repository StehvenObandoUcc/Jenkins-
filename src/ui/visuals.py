import streamlit as st


def inject_css() -> None:
    """Injects a Jenkins-inspired operations theme."""
    st.markdown(
        """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap');

        :root {
            --blueprint-ink: #11253c;
            --release-blue: #1f63ff;
            --signal-green: #18794e;
            --alert-amber: #b7791f;
            --danger-red: #bb445a;
            --console-coal: #0d1622;
            --parchment-panel: rgba(251, 253, 255, 0.92);
            --steel-border: rgba(17, 37, 60, 0.12);
            --steel-border-strong: rgba(17, 37, 60, 0.22);
            --steel-muted: #5e7188;
            --panel-shadow: 0 14px 40px rgba(17, 37, 60, 0.06);
        }

        .stApp {
            color: var(--blueprint-ink);
            font-family: 'IBM Plex Sans', sans-serif;
            background: linear-gradient(180deg, #f3f7fb 0%, #edf2f7 100%);
        }

        [data-testid="stAppViewContainer"] {
            background-image:
                linear-gradient(rgba(31, 99, 255, 0.035) 1px, transparent 1px),
                linear-gradient(90deg, rgba(31, 99, 255, 0.035) 1px, transparent 1px);
            background-size: 28px 28px;
        }

        .jenkins-header,
        .server-card,
        .queue-item,
        .deploy-item,
        .ops-card,
        .pipeline-shell {
            background: var(--parchment-panel);
            border: 1px solid var(--steel-border);
            box-shadow: var(--panel-shadow);
        }

        .jenkins-header {
            border-radius: 18px;
            margin-bottom: 20px;
            padding: 20px 24px 18px;
            position: relative;
            overflow: hidden;
        }

        .jenkins-header::before {
            content: "";
            position: absolute;
            inset: 0 auto 0 0;
            width: 8px;
            background: linear-gradient(180deg, var(--release-blue), #5aa2ff);
        }

        .jenkins-kicker {
            font-size: 12px;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            color: var(--steel-muted);
            margin-bottom: 8px;
            font-weight: 600;
        }

        .jenkins-header h1 {
            margin: 0;
            font-size: 30px;
            line-height: 1.15;
            color: var(--blueprint-ink);
        }

        .jenkins-header p {
            margin: 10px 0 0;
            color: var(--steel-muted);
            font-size: 14px;
            max-width: 720px;
        }

        .section-title {
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: var(--steel-muted);
            margin-bottom: 10px;
            display: inline-block;
        }

        .ops-card {
            border-radius: 16px;
            padding: 16px 18px;
            min-height: 116px;
        }

        .ops-card.tone-blue { border-color: rgba(31, 99, 255, 0.22); }
        .ops-card.tone-green { border-color: rgba(24, 121, 78, 0.24); }
        .ops-card.tone-amber { border-color: rgba(183, 121, 31, 0.26); }
        .ops-card.tone-red { border-color: rgba(187, 68, 90, 0.22); }

        .ops-label {
            font-size: 12px;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: var(--steel-muted);
            margin-bottom: 10px;
            font-weight: 700;
        }

        .ops-value {
            font-size: 26px;
            line-height: 1.1;
            color: var(--blueprint-ink);
            font-weight: 700;
            margin-bottom: 8px;
        }

        .ops-copy {
            font-size: 13px;
            color: var(--steel-muted);
            line-height: 1.45;
        }

        .server-card {
            border-radius: 14px;
            padding: 14px 16px;
            margin-bottom: 10px;
        }

        .server-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 10px;
        }

        .server-name {
            font-weight: 700;
            font-size: 15px;
            color: var(--blueprint-ink);
        }

        .server-meta {
            color: var(--steel-muted);
            font-size: 12px;
            margin-top: 6px;
        }

        .server-status {
            font-size: 12px;
            padding: 4px 10px;
            border-radius: 999px;
            display: inline-block;
            font-weight: 700;
            border: 1px solid transparent;
        }

        .status-free {
            background-color: rgba(24, 121, 78, 0.1);
            color: var(--signal-green);
            border-color: rgba(24, 121, 78, 0.16);
        }

        .status-busy {
            background-color: rgba(31, 99, 255, 0.1);
            color: var(--release-blue);
            border-color: rgba(31, 99, 255, 0.16);
        }

        .pipeline-shell {
            border-radius: 18px;
            padding: 18px;
        }

        .pipeline-track {
            margin-top: 6px;
        }

        .stage-card {
            text-align: center;
            padding: 14px 8px;
            border-radius: 16px;
            border: 1px solid var(--steel-border);
            background: rgba(255, 255, 255, 0.78);
            min-height: 108px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }

        .stage-step {
            font-size: 11px;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: var(--steel-muted);
            margin-bottom: 6px;
            font-weight: 700;
        }

        .stage-pending {
            border-color: var(--steel-border);
            background: rgba(248, 250, 252, 0.85);
        }

        .stage-running {
            border-color: rgba(31, 99, 255, 0.28);
            background: rgba(236, 243, 255, 0.94);
            box-shadow: inset 0 0 0 1px rgba(31, 99, 255, 0.08);
        }

        .stage-success {
            border-color: rgba(24, 121, 78, 0.24);
            background: rgba(233, 248, 240, 0.94);
        }

        .stage-failed {
            border-color: rgba(187, 68, 90, 0.22);
            background: rgba(253, 240, 243, 0.96);
        }

        .stage-name {
            font-weight: 700;
            font-size: 15px;
            color: var(--blueprint-ink);
        }

        .stage-status-text {
            font-size: 11px;
            color: var(--steel-muted);
            margin-top: 6px;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            font-weight: 700;
        }

        .stage-arrow {
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 22px;
            color: var(--steel-muted);
            padding-top: 38px;
        }

        .queue-item {
            border-radius: 14px;
            padding: 12px 14px;
            margin-bottom: 8px;
        }

        .queue-top {
            display: flex;
            justify-content: space-between;
            gap: 8px;
            margin-bottom: 6px;
            font-size: 11px;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: var(--steel-muted);
            font-weight: 700;
        }

        .queue-name {
            font-size: 15px;
            font-weight: 700;
            color: var(--blueprint-ink);
        }

        .log-console {
            background: var(--console-coal);
            color: #d3deeb;
            font-family: 'IBM Plex Mono', monospace;
            font-size: 12px;
            padding: 18px;
            border-radius: 18px;
            max-height: 360px;
            overflow-y: auto;
            line-height: 1.65;
            border: 1px solid rgba(142, 165, 191, 0.18);
            box-shadow: inset 0 1px 0 rgba(255,255,255,0.02);
        }

        .log-entry {
            margin: 0;
            padding: 1px 0;
            word-break: break-word;
        }

        .deploy-item {
            border-radius: 14px;
            padding: 12px 14px;
            margin-bottom: 8px;
            border-left: 4px solid var(--signal-green);
        }

        .deploy-item.production-live {
            border-left-color: var(--release-blue);
        }

        .deploy-item.production-empty {
            border-left-color: var(--danger-red);
        }

        .deploy-name {
            font-weight: 700;
            color: var(--blueprint-ink);
        }

        .deploy-meta {
            margin-top: 6px;
            color: var(--steel-muted);
            font-size: 12px;
        }

        .stButton > button {
            min-height: 48px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 13px;
            border: 1px solid var(--steel-border-strong);
            background: rgba(255, 255, 255, 0.92);
            color: var(--blueprint-ink);
            box-shadow: var(--panel-shadow);
        }

        .stButton > button:hover {
            border-color: rgba(31, 99, 255, 0.28);
            color: var(--release-blue);
        }

        .stButton > button:disabled {
            background: rgba(239, 244, 249, 0.9);
            color: #8b9aae;
            border-color: rgba(17, 37, 60, 0.08);
            box-shadow: none;
        }

        .stTextInput input {
            border-radius: 14px;
            border: 1px solid var(--steel-border);
            background: rgba(255,255,255,0.92);
        }

        .stAlert {
            border-radius: 14px;
        }
    </style>
    """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    """Renders the Jenkins-like header bar."""
    st.markdown(
        """
    <div class="jenkins-header">
        <div class="jenkins-kicker">Build Control Deck</div>
        <h1>Jenkins CI/CD Simulator</h1>
        <p>Observe queue flow, active stages, emergency stage rollbacks, and production reversions from a single operations surface.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )


def render_signal_card(title: str, value: str, detail: str, tone: str = "blue") -> None:
    """Renders a compact operations summary card."""
    st.markdown(
        f"""
    <div class="ops-card tone-{tone}">
        <div class="ops-label">{title}</div>
        <div class="ops-value">{value}</div>
        <div class="ops-copy">{detail}</div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def render_server_card(name: str, status: str, job: str) -> None:
    """Renders a single server or agent card."""
    is_free: bool = status == "Free"
    status_class: str = "status-free" if is_free else "status-busy"
    label: str = "Idle" if is_free else "Running"
    current_job: str = "No workload assigned." if is_free else f"Current job: {job}"

    st.markdown(
        f"""
    <div class="server-card">
        <div class="server-top">
            <div class="server-name">{name}</div>
            <span class="server-status {status_class}">{label}</span>
        </div>
        <div class="server-meta">{current_job}</div>
    </div>
    """,
        unsafe_allow_html=True,
    )


def render_pipeline_stages(stages: list[dict[str, str]]) -> None:
    """Renders the pipeline stages as a horizontal flow with arrows."""
    if not stages:
        st.info("No active pipeline.")
        return

    cols = st.columns(len(stages) * 2 - 1)
    col_idx: int = 0
    stage_idx: int = 0

    while stage_idx < len(stages):
        stage: dict[str, str] = stages[stage_idx]
        status: str = stage["status"]

        status_class: str = f"stage-{status}"
        icon_map: dict[str, str] = {
            "pending": "&#9711;",
            "running": "&#9881;",
            "success": "&#10004;",
            "failed": "&#10008;",
        }
        icon: str = icon_map.get(status, "&#9711;")

        with cols[col_idx]:
            st.markdown(
                f"""
            <div class="stage-card {status_class}">
                <div class="stage-step">Stage {stage_idx + 1}</div>
                <div style="font-size:20px;">{icon}</div>
                <div class="stage-name">{stage['name']}</div>
                <div class="stage-status-text">{status.upper()}</div>
            </div>
            """,
                unsafe_allow_html=True,
            )

        if stage_idx < len(stages) - 1:
            col_idx = col_idx + 1
            with cols[col_idx]:
                st.markdown('<div class="stage-arrow">&#10148;</div>', unsafe_allow_html=True)

        col_idx = col_idx + 1
        stage_idx = stage_idx + 1

def render_queue(jobs: list[dict[str, str | int]]) -> None:
    """Renders the job queue visually."""
    if not jobs:
        st.markdown('<p style="color:#5e7188; font-size:13px;">Queue is empty.</p>', unsafe_allow_html=True)
        return

    queue_index: int = 1
    for job in jobs:
        st.markdown(
            f"""
        <div class="queue-item">
            <div class="queue-top">
                <span>Queued</span>
                <span>Position {queue_index}</span>
            </div>
            <div class="queue-name">{job['name']}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
        queue_index = queue_index + 1


def render_log_console(logs: list[str]) -> None:
    """Renders the log console like a Jenkins terminal output."""
    if not logs:
        content: str = "<p class='log-entry' style='color:#7c90a8;'>No logs yet...</p>"
    else:
        lines: list[str] = []
        for log in logs:
            lines = lines + [f"<p class='log-entry'>{log}</p>"]
        content = "".join(lines)

    st.markdown(f'<div class="log-console">{content}</div>', unsafe_allow_html=True)


def render_deploy_history(history: list[dict[str, str]]) -> None:
    """Renders the deployment stack history."""
    if not history:
        st.markdown('<p style="color:#5e7188; font-size:13px;">No deployments yet.</p>', unsafe_allow_html=True)
        return

    for item in history:
        st.markdown(
            f"""
        <div class="deploy-item">
            <div class="deploy-name">{item['name']}</div>
            <div class="deploy-meta">Target server: {item.get('server', 'N/A')}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )


def render_production_status(current_version: dict[str, str] | None) -> None:
    """Renders the current production version after deploys or rollbacks."""
    if current_version is None:
        st.markdown(
            """
        <div class="deploy-item production-empty">
            <div class="deploy-name">Production Empty</div>
            <div class="deploy-meta">There is no live version after the latest rollback.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )
        return

    st.markdown(
        f"""
    <div class="deploy-item production-live">
        <div class="deploy-name">{current_version['name']}</div>
        <div class="deploy-meta">Live on {current_version.get('server', 'N/A')}</div>
    </div>
    """,
        unsafe_allow_html=True,
    )
