import os
from backend.connections import get_mongo_client

def get_metrics(run_id):
    with get_mongo_client() as client:
        database = client[os.getenv("MONGO_DATABASE")]

        results = database["metrics"].find(
            {"runID": run_id},
            {"_id": 0}
        ).sort("step", 1)

        return list(results)

def get_hyperparameters(run_id):
    with get_mongo_client() as client:
        database = client[os.getenv("MONGO_DATABASE")]

        return database["hyperparameters"].find_one(
            {"runID": run_id},
            {"_id": 0}
        )