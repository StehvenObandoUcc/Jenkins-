from __future__ import annotations

import streamlit as st

from src.data_structures.agentes_array import AgentsArray
from src.data_structures.cola_jobs import JobQueue
from src.data_structures.lista_logs import LogViewer
from src.data_structures.pila_rollback import DeploymentStack
from src.data_structures.pipeline_lista import PipelineLinkedList
from src.ui.visuals import (
    inject_css,
    render_deploy_history,
    render_header,
    render_log_console,
    render_pipeline_stages,
    render_production_status,
    render_queue,
    render_server_card,
    render_signal_card,
)


INITIAL_LOGS: tuple[str, ...] = (
    "SYSTEM: Jenkins CI/CD Simulator initialized.",
    "SYSTEM: 4 build agents online (Ubuntu, Windows, macOS, Alpine).",
    "SYSTEM: Waiting for jobs...",
)


def initialize_app_state() -> None:
    if "agents" not in st.session_state:
        st.session_state["agents"] = AgentsArray()
    if "queue" not in st.session_state:
        st.session_state["queue"] = JobQueue()
    if "deploy_stack" not in st.session_state:
        st.session_state["deploy_stack"] = DeploymentStack()
    if "logs" not in st.session_state:
        viewer = LogViewer()
        for entry in INITIAL_LOGS:
            viewer.add(entry)
        st.session_state["logs"] = viewer
    if "pipeline" not in st.session_state:
        st.session_state["pipeline"] = PipelineLinkedList()
    if "active_job" not in st.session_state:
        st.session_state["active_job"] = None
    if "job_counter" not in st.session_state:
        st.session_state["job_counter"] = 0
    if "action" not in st.session_state:
        st.session_state["action"] = ""
    if "status_banner" not in st.session_state:
        st.session_state["status_banner"] = None


def set_action_push() -> None:
    st.session_state["action"] = "push"


def set_action_advance() -> None:
    st.session_state["action"] = "advance"


def set_action_rollback() -> None:
    st.session_state["action"] = "rollback"


def _set_status_banner(kind: str, message: str) -> None:
    st.session_state["status_banner"] = {"kind": kind, "message": message}


def _dispatch_next_job() -> None:
    agents: AgentsArray = st.session_state["agents"]
    queue: JobQueue = st.session_state["queue"]
    logs: LogViewer = st.session_state["logs"]
    pipeline: PipelineLinkedList = st.session_state["pipeline"]

    if st.session_state["active_job"] is not None or queue.is_empty():
        return

    free_index = agents.find_free()
    if free_index == -1:
        logs.add("INFO: All agents are busy. The queued job will wait.")
        _set_status_banner("warning", "All agents are busy. The queued job will wait.")
        return

    next_job = queue.dequeue()
    if next_job is None:
        return

    job_name = str(next_job["name"])
    logs.add(f"QUEUE: Job '{job_name}' dequeued for execution.")
    logs.add(f"ASSIGN: {agents.assign_job(free_index, job_name)}")
    next_job["agent_index"] = free_index
    st.session_state["active_job"] = next_job
    pipeline.reset()
    logs.add(f"PIPELINE: {pipeline.start()}")


def _handle_push() -> None:
    queue: JobQueue = st.session_state["queue"]
    logs: LogViewer = st.session_state["logs"]

    st.session_state["job_counter"] = st.session_state["job_counter"] + 1
    job_name = f"Build #{st.session_state['job_counter']}"
    job: dict[str, str | int] = {"name": job_name, "agent_index": -1}

    logs.add(f"TRIGGER: Push received for '{job_name}'.")
    logs.add(f"QUEUE: {queue.enqueue(job)}")
    _set_status_banner("info", f"'{job_name}' entered the queue.")

    if st.session_state["active_job"] is None:
        _dispatch_next_job()
    else:
        logs.add("INFO: A pipeline is already running. The job remains queued.")


def _handle_advance() -> None:
    agents: AgentsArray = st.session_state["agents"]
    queue: JobQueue = st.session_state["queue"]
    deploy_stack: DeploymentStack = st.session_state["deploy_stack"]
    logs: LogViewer = st.session_state["logs"]
    pipeline: PipelineLinkedList = st.session_state["pipeline"]
    active_job = st.session_state["active_job"]

    if active_job is None:
        logs.add("WARN: No active job to advance.")
        _set_status_banner("warning", "There is no active job to advance.")
        return

    message = pipeline.advance_stage()
    logs.add(f"STAGE: {message}")

    if not pipeline.is_complete():
        _set_status_banner("info", message)
        return

    agent_index = int(active_job["agent_index"])
    job_name = str(active_job["name"])
    logs.add(f"RELEASE: {agents.release_server(agent_index)}")

    version = {"name": job_name, "server": AgentsArray.NAMES[agent_index]}
    logs.add(f"DEPLOY: {deploy_stack.push(version)}")
    st.session_state["active_job"] = None
    logs.add(f"SUCCESS: '{job_name}' deployed to production.")
    _set_status_banner("success", f"'{job_name}' was deployed successfully.")

    if queue.is_empty():
        logs.add("QUEUE: No more jobs waiting.")
        return

    _dispatch_next_job()


def _handle_rollback() -> None:
    deploy_stack: DeploymentStack = st.session_state["deploy_stack"]
    logs: LogViewer = st.session_state["logs"]
    pipeline: PipelineLinkedList = st.session_state["pipeline"]
    active_job = st.session_state["active_job"]

    if active_job is not None:
        if not pipeline.can_rollback_stage():
            logs.add("ROLLBACK: The active pipeline is already at the first stage.")
            _set_status_banner("warning", "The active pipeline must advance at least one stage before rollback.")
            return

        message = pipeline.rollback_stage()
        logs.add(f"ROLLBACK: {message}")
        _set_status_banner("warning", f"Pipeline rollback completed. {message}")
        return

    if deploy_stack.is_empty():
        logs.add("ROLLBACK: No versions to rollback.")
        _set_status_banner("warning", "No deployed versions are available for rollback.")
        return

    rolled_version = deploy_stack.pop()
    if rolled_version is None:
        logs.add("ROLLBACK: No versions to rollback.")
        _set_status_banner("warning", "No deployed versions are available for rollback.")
        return

    logs.add(f"ROLLBACK: Version '{rolled_version['name']}' removed from production.")
    current_version = deploy_stack.peek()
    if current_version is None:
        logs.add("ROLLBACK: No previous version. Production is empty.")
        _set_status_banner("warning", "Production rollback completed. There is no live version now.")
    else:
        logs.add(f"ROLLBACK: Reverted to '{current_version['name']}'.")
        _set_status_banner("warning", f"Production rollback completed. Active version: {current_version['name']}.")


def process_pending_action() -> None:
    action = st.session_state.get("action", "")

    if action == "push":
        _handle_push()
    elif action == "advance":
        _handle_advance()
    elif action == "rollback":
        _handle_rollback()

    st.session_state["action"] = ""


def _render_status_banner() -> None:
    status_banner = st.session_state.get("status_banner")
    if status_banner is None:
        return

    if status_banner["kind"] == "success":
        st.success(status_banner["message"])
    elif status_banner["kind"] == "warning":
        st.warning(status_banner["message"])
    else:
        st.info(status_banner["message"])

    st.session_state["status_banner"] = None


def _rollback_ui_state(
    active_job: dict[str, str | int] | None,
    pipeline: PipelineLinkedList,
    deploy_stack: DeploymentStack,
) -> tuple[str, bool, str, str]:
    if active_job is not None:
        return (
            "\u21A9 Rollback de Fase",
            not pipeline.can_rollback_stage(),
            "Returns the active pipeline to the previous project phase.",
            "Pipeline mode",
        )

    return (
        "\u26A0 Rollback de Produccion",
        deploy_stack.is_empty(),
        "Reverts the live version stored in the deployment stack.",
        "Production mode",
    )


def render_dashboard() -> None:
    agents: AgentsArray = st.session_state["agents"]
    queue: JobQueue = st.session_state["queue"]
    deploy_stack: DeploymentStack = st.session_state["deploy_stack"]
    logs: LogViewer = st.session_state["logs"]
    pipeline: PipelineLinkedList = st.session_state["pipeline"]
    active_job = st.session_state["active_job"]

    current_stage = pipeline.current_stage_name() or "Standby"
    current_stage_index = pipeline.current_stage_index()
    stage_detail = "No pipeline is running."
    if current_stage_index >= 0:
        stage_detail = f"Stage {current_stage_index + 1} of {len(PipelineLinkedList.STAGES)} is active."

    rollback_label, rollback_disabled, rollback_detail, rollback_mode = _rollback_ui_state(
        active_job,
        pipeline,
        deploy_stack,
    )
    live_version = deploy_stack.peek()
    live_version_name = "None" if live_version is None else str(live_version["name"])
    active_job_name = "Waiting" if active_job is None else str(active_job["name"])

    inject_css()
    render_header()
    _render_status_banner()

    summary_cols = st.columns(4)
    with summary_cols[0]:
        render_signal_card(
            "Active Job",
            active_job_name,
            "Current workload assigned to the build fleet.",
            "blue" if active_job is not None else "amber",
        )
    with summary_cols[1]:
        render_signal_card(
            "Current Stage",
            current_stage,
            stage_detail,
            "blue" if current_stage_index >= 0 else "amber",
        )
    with summary_cols[2]:
        render_signal_card(
            "Rollback Mode",
            rollback_mode,
            rollback_detail,
            "amber",
        )
    with summary_cols[3]:
        render_signal_card(
            "Live Release",
            live_version_name,
            "Version currently visible in production.",
            "green" if live_version is not None else "red",
        )

    left_col, right_col = st.columns([1.05, 2.15], gap="large")

    with left_col:
        st.markdown('<div class="section-title">Build Agents (Fixed Array)</div>', unsafe_allow_html=True)
        for server in agents.get_status():
            render_server_card(server["server"], server["status"], server["job"])

        st.markdown("---")
        st.markdown('<div class="section-title">Job Queue (FIFO)</div>', unsafe_allow_html=True)
        render_queue(queue.get_waiting_jobs())

        st.markdown("---")
        st.button("Push New Job", key="btn_push", use_container_width=True, on_click=set_action_push)

        st.markdown("---")
        st.markdown('<div class="section-title">Deploy History (LIFO Stack)</div>', unsafe_allow_html=True)
        render_deploy_history(deploy_stack.get_history())

        st.markdown("---")
        st.markdown('<div class="section-title">Current Production</div>', unsafe_allow_html=True)
        render_production_status(deploy_stack.peek())

    with right_col:
        st.markdown('<div class="section-title">Pipeline Flow</div>', unsafe_allow_html=True)

        if active_job is None:
            st.info("Push a job to start the pipeline, or use production rollback if a release is already live.")
        else:
            agent_index = int(active_job["agent_index"])
            st.markdown(
                (
                    "<div class='ops-card tone-blue' style='margin-bottom:16px;'>"
                    "<div class='ops-label'>Execution Context</div>"
                    f"<div class='ops-value'>{active_job['name']}</div>"
                    f"<div class='ops-copy'>Running on {AgentsArray.NAMES[agent_index]} | Current stage: {current_stage}</div>"
                    "</div>"
                ),
                unsafe_allow_html=True,
            )
            render_pipeline_stages(pipeline.get_stages())

        st.markdown("---")
        advance_col, rollback_col = st.columns(2)
        with advance_col:
            st.button(
                "\u2699 Advance Current Stage",
                key="btn_advance",
                use_container_width=True,
                on_click=set_action_advance,
            )
        with rollback_col:
            st.button(
                rollback_label,
                key="btn_rollback",
                use_container_width=True,
                on_click=set_action_rollback,
                disabled=rollback_disabled,
            )

        st.caption(rollback_detail)
        if active_job is not None and rollback_disabled:
            st.caption("Advance at least one stage first so the pipeline has somewhere to roll back.")
        if active_job is None and rollback_disabled:
            st.caption("Production rollback becomes available after at least one successful deploy.")

    st.markdown("---")
    st.markdown('<div class="section-title">Console Output</div>', unsafe_allow_html=True)
    keyword = st.text_input("Filter logs", key="log_filter", placeholder="Type keyword to filter...")
    visible_logs = logs.filter_logs(keyword) if keyword else logs.get_all()
    render_log_console(visible_logs)
