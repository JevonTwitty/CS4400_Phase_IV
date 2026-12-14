DROP DATABASE IF EXISTS MiniWandB;
CREATE DATABASE IF NOT EXISTS MiniWandB;
USE MiniWandB;

CREATE TABLE user (
    userID INT PRIMARY KEY AUTO_INCREMENT,
    user_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE project (
    projectID INT PRIMARY KEY,
    projectOwner INT NOT NULL REFERENCES user(userID),
    project_name VARCHAR(100) NOT NULL,
    project_description TEXT
);

CREATE TABLE run (
    runID INT PRIMARY KEY AUTO_INCREMENT,
    run_name VARCHAR(100) NOT NULL,
    run_status VARCHAR(20) NOT NULL DEFAULT 'Pending' CHECK (run_status IN ('Pending', 'Running', 'Completed', 'Failed')),
    accuracy FLOAT CHECK (accuracy BETWEEN 0 AND 1),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP(),
    projectID INT NOT NULL REFERENCES project(projectID),
    modelID INT NOT NULL REFERENCES model(modelID),
    datasetID INT NOT NULL REFERENCES dataset(datasetID)
);

CREATE TABLE model (
    modelID INT PRIMARY KEY,
    model_name VARCHAR(100) NOT NULL
);

CREATE TABLE dataset (
    datasetID INT PRIMARY KEY,
    dataset_name VARCHAR(100) NOT NULL,
    num_rows INT NOT NULL CHECK (num_rows >= 1)
);