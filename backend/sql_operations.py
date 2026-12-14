from backend.connections import get_mysql_connection

def execute_read(query, params=()):
    with get_mysql_connection() as connection:
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()

def execute_write_update(query, params=()):
    with get_mysql_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, params)
        connection.commit()

def get_projects():
    return execute_read("SELECT * FROM project")

def get_models():
    return execute_read("SELECT * FROM model")

def get_datasets():
    return execute_read("SELECT * FROM dataset")

def get_runs(project_id=None, model_id=None):
    query = """
        SELECT r.*, p.project_name, m.model_name, d.dataset_name
        FROM run AS r
        JOIN project AS p ON r.projectID = p.projectID
        JOIN model AS m ON r.modelID = m.modelID
        JOIN dataset AS d ON r.datasetID = d.datasetID
        WHERE 1 = 1
    """
    params = []

    if project_id is not None:
        query += " AND r.projectID = %s"
        params.append(project_id)

    if model_id is not None:
        query += " AND r.modelID = %s"
        params.append(model_id)

    return execute_read(query, tuple(params))

# run(runID, run_name, run_status, accuracy, created_at, projectID, modelID, datasetID)
def create_run(name, project_id, model_id, dataset_id):
    query = """
        INSERT INTO run(run_name, projectID, modelID, datasetID)
        VALUES(%s, %s, %s, %s)
    """

    return execute_write_update(query, (name, project_id, model_id, dataset_id))

def update_run(run_id, name, status, accuracy):
    query = """
        UPDATE run
        SET run_name = %s,
            run_status = %s,
            accuracy = %s
        WHERE runID = %s
    """

    return execute_write_update(
        query, (name, status, accuracy, run_id)
    )

def get_model_statistics(project_id):
    query = """
        SELECT
            m.modelID,
            m.model_name,
            p.project_name,
            COUNT(*) AS completed_runs,
            AVG(r.accuracy) AS avg_accuracy,
            MAX(r.accuracy) AS best_accuracy
        FROM run AS r
        JOIN model AS m ON r.modelID = m.modelID
        JOIN project AS p ON r.projectID = p.projectID
        WHERE r.projectID = %s
            AND r.run_status = 'Completed'
        GROUP BY m.modelID, m.model_name,
                 p.projectID, p.project_name
        ORDER BY avg_accuracy DESC
    """

    return execute_read(query, (project_id,))