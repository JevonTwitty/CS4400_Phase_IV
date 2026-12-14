import streamlit as st
import pandas as pd

from backend.sql_operations import (
    get_projects,
    get_models,
    get_datasets,
    get_runs,
    get_model_statistics,
    create_run,
    update_run
)

from backend.nosql_operations import (
    get_metrics,
    get_hyperparameters
)


def render_experiment_runs(projects, models):
    st.header("Experiment Runs")

    col1, col2 = st.columns(2)

    project_id = col1.selectbox(
        "Project",
        [None] + list(projects),
        format_func=lambda x: projects.get(x, "All Projects"),
        key="filter_project"
    )

    model_id = col2.selectbox(
        "Model",
        [None] + list(models),
        format_func=lambda x: models.get(x, "All Models"),
        key="filter_model"
    )

    runs = get_runs(project_id, model_id)

    if not runs:
        st.info("No experiment runs found.")
        return

    st.dataframe(pd.DataFrame(runs), hide_index=True)

    run_options = {
        r["runID"]: f'{r["runID"]} - {r["run_name"]}'
        for r in runs
    }

    run_id = st.selectbox(
        "Select Run",
        list(run_options),
        format_func=run_options.get,
        key="view_run"
    )

    st.subheader("Training Metrics")

    metrics = get_metrics(run_id)

    if metrics:
        st.line_chart(
            pd.DataFrame(metrics),
            x="step",
            y=["train_loss", "val_loss"]
        )
    else:
        st.info("No training metrics available.")

    st.subheader("Hyperparameters")

    hyperparameters = get_hyperparameters(run_id)

    if hyperparameters:
        st.json(hyperparameters)
    else:
        st.info("No hyperparameters available.")


def render_model_statistics(projects):
    st.header("Model Statistics")

    if not projects:
        st.info("No projects available.")
        return

    project_id = st.selectbox(
        "Project",
        list(projects),
        format_func=projects.get,
        key="statistics_project"
    )

    statistics = get_model_statistics(project_id)

    if not statistics:
        st.info("No completed runs available.")
        return

    df = pd.DataFrame(statistics)

    st.dataframe(df, hide_index=True)

    st.bar_chart(
        df,
        x="model_name",
        y=["avg_accuracy", "best_accuracy"]
    )


def render_create_run(projects, models, datasets):
    st.header("Create Experiment Run")

    if not projects or not models or not datasets:
        st.warning("Projects, models, and datasets must be available.")
        return

    with st.form("create_run_form"):
        name = st.text_input("Run Name").strip()

        project_id = st.selectbox(
            "Project", list(projects),
            format_func=projects.get
        )

        model_id = st.selectbox(
            "Model", list(models),
            format_func=models.get
        )

        dataset_id = st.selectbox(
            "Dataset", list(datasets),
            format_func=datasets.get
        )

        submitted = st.form_submit_button("Create Run")

    if not submitted:
        return

    if not name:
        st.error("Run name cannot be empty.")
        return

    create_run(name, project_id, model_id, dataset_id)

    st.session_state["message"] = "Run created successfully."
    st.rerun()


def render_update_run():
    st.header("Update Experiment Run")

    runs = get_runs()

    if not runs:
        st.info("No experiment runs available.")
        return

    run_options = {r["runID"]: r for r in runs}

    run_id = st.selectbox(
        "Select Run",
        list(run_options),
        format_func=lambda x: f'{x} - {run_options[x]["run_name"]}',
        key="update_run"
    )

    run = run_options[run_id]

    with st.form(f"update_run_form_{run_id}"):
        name = st.text_input("Run Name", run["run_name"]).strip()
        status = st.text_input("Run Status", run["run_status"] or "").strip()

        accuracy = st.text_input(
            "Accuracy",
            "" if run["accuracy"] is None else str(run["accuracy"])
        ).strip()

        submitted = st.form_submit_button("Update Run")

    if not submitted:
        return

    if not name or not status:
        st.error("Run name and status cannot be empty.")
        return

    try:
        accuracy = float(accuracy) if accuracy else None
    except ValueError:
        st.error("Accuracy must be a number or left empty.")
        return

    if accuracy is not None and not 0 <= accuracy <= 1:
        st.error("Accuracy must be between 0 and 1.")
        return

    update_run(run_id, name, status, accuracy)

    st.session_state["message"] = "Run updated successfully."
    st.rerun()


def main():
    st.set_page_config(page_title="MiniWandB", layout="wide")
    st.title("MiniWandB")
    st.caption("Machine Learning Experiment Tracker")

    if "message" in st.session_state:
        st.success(st.session_state.pop("message"))

    projects = {
        p["projectID"]: p["project_name"]
        for p in get_projects()
    }

    models = {
        m["modelID"]: m["model_name"]
        for m in get_models()
    }

    datasets = {
        d["datasetID"]: d["dataset_name"]
        for d in get_datasets()
    }

    render_experiment_runs(projects, models)
    st.divider()

    render_model_statistics(projects)
    st.divider()

    render_create_run(projects, models, datasets)
    st.divider()

    render_update_run()


if __name__ == "__main__":
    main()