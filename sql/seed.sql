USE MiniWandb;

INSERT INTO users(userID, user_name, email)
VALUES
    (1, 'Alex Morgan', 'alex@example.com'),
    (2, 'Sarah Chen',	'sarah@example.com'),
    (3, 'Daniel Kim',	'daniel@example.com');

INSERT INTO project(projectID, projectOwner, project_name, project_description)
VALUES
    (1, 1, 'Image Classification' 'Comparing neural network models on image classification benchmarks.'),
    (2, 1, 'Fine-Grained Classification', 'Evaluating model performance on images with a larger number of classes.'),
    (3, 2, 'Sentiment Analysis', 'Investigating sequence models for sentiment classification.'),
    (4, 3, 'News Classification', 'Comparing sequence models for document classification.');

INSERT INTO model(modelID, model_name)
VALUES
    (1, 'ResNet-18'),
    (2, 'ViT-Tiny'),
    (3, 'LSTM'),
    (4, 'Transformer'),
    (5, 'Mamba-2');

INSERT INTO dataset(datasetID, dataset_name, num_rows)
VALUES
    (1, 'CIFAR-10', 60000),
    (2, 'CIFAR-100', 60000),
    (3, 'IMDb', 50000),
    (4, 'AG News', 127600);

INSERT INTO run(runID, run_name, run_status, accuracy, created_at, projectID, modelID, datasetID)
VALUES
    -- Image Classification Project
    (1, 'resnet-baseline', 'Completed', 0.864, '2026-11-01 09:00:00', 1, 1, 1),
    (2, 'resnet-lr-small', 'Completed', 0.892, '2026-11-02 10:30:00', 1, 1, 1),
    (3, 'resnet-batch64', 'Completed', 0.878, '2026-11-03 12:00:00', 1, 1, 1),
    (4, 'vit-baseline', 'Completed', 0.851, '2026-11-04 14:00:00', 1, 2, 1),
    (5, 'vit-lr-small', 'Completed', 0.905, '2026-11-05 09:30:00', 1, 2, 1),
    (6, 'vit-batch128', 'Failed', NULL, '2026-11-06 11:00:00', 1, 2, 1),

    -- Image Classification Project 2
    (7, 'resnet-baseline', 'Completed', 0.641, '2026-11-07 08:00:00', 2, 1, 2),
    (8, 'resnet-augmentation', 'Completed', 0.692, '2026-11-08 10:00:00', 2, 1, 2),
    (9, 'resnet-long-training', 'Completed', 0.713, '2026-11-09 13:30:00', 2, 1, 2),
    (10, 'vit-baseline', 'Completed', 0.658, '2026-11-10 09:00:00', 2, 2, 2),
    (11, 'vit-augmentation', 'Completed', 0.724, '2026-11-11 15:00:00', 2, 2, 2),
    (12, 'vit-long-training', 'Running', NULL, '2026-12-12 17:00:00', 2, 2, 2),

    -- Sentiment Analysis Project
    (13, 'lstm-baseline', 'Completed', 0.823, '2026-11-13 09:00:00', 3, 3, 3),
    (14, 'lstm-hidden256', 'Completed', 0.851, '2026-11-14 11:00:00', 3, 3, 3),
    (15, 'transformer-baseline', 'Completed', 0.882, '2026-11-15 12:30:00', 3, 4, 3),
    (16, 'transformer-deep', 'Completed', 0.901, '2026-11-16 14:00:00', 3, 4, 3),
    (17, 'mamba-baseline', 'Completed', 0.894, '2026-11-17 10:00:00', 3, 5, 3),
    (18, 'mamba-hidden256', 'Completed', 0.913, '2026-11-18 15:30:00', 3, 5, 3),

    -- News Classification Project
    (19, 'lstm-baseline', 'Completed', 0.887, '2026-11-19 09:00:00', 4, 3, 4),
    (20, 'lstm-hidden512', 'Completed', 0.902, '2026-11-20 10:30:00', 4, 3, 4),
    (21, 'transformer-baseline', 'Completed', 0.921, '2026-11-21 13:00:00', 4, 4, 4),
    (22, 'transformer-deep', 'Failed', NULL, '2026-11-22 11:00:00', 4, 4, 4),
    (23, 'mamba-baseline', 'Completed', 0.934, '2026-11-23 14:30:00', 4, 5, 4),
    (24, 'mamba-deep', 'Pending', NULL, '2026-12-12 16:00:00', 4, 5, 4);