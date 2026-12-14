db = db.getSiblingDB("MiniWandB");
db.dropDatabase();

db.createCollection("hyperparameters")

db.hyperparameters.insertMany([
    // Image Classification Project
    { runID: 1, learning_rate: 0.001, batch_size: 32, optimizer: "adam", epochs: 100, weight_decay: 0.0001 },
    { runID: 2, learning_rate: 0.0001, batch_size: 32, optimizer: "adam", epochs: 100, weight_decay: 0.0001 },
    { runID: 3, learning_rate: 0.001, batch_size: 64, optimizer: "adam", epochs: 100, weight_decay: 0.0001 },
    { runID: 4, learning_rate: 0.001, batch_size: 32, optimizer: "adamw", epochs: 100, num_heads: 3, num_layers: 12 },
    { runID: 5, learning_rate: 0.0001, batch_size: 32, optimizer: "adamw", epochs: 100, num_heads: 3, num_layers: 12 },
    { runID: 6, learning_rate: 0.001, batch_size: 128, optimizer: "adamw", epochs: 100, num_heads: 3, num_layers: 12 },

    // Image Classification Project 2
    { runID: 7, learning_rate: 0.001, batch_size: 32, optimizer: "adam", epochs: 100, augmentation: false },
    { runID: 8, learning_rate: 0.001, batch_size: 32, optimizer: "adam", epochs: 100, augmentation: true },
    { runID: 9, learning_rate: 0.001, batch_size: 32, optimizer: "adam", epochs: 150, augmentation: false },
    { runID: 10, learning_rate: 0.001, batch_size: 32, optimizer: "adamw", epochs: 100, augmentation: false, num_heads: 3, num_layers: 12 },
    { runID: 11, learning_rate: 0.001, batch_size: 32, optimizer: "adamw", epochs: 100, augmentation: true, num_heads: 3, num_layers: 12 },
    { runID: 12, learning_rate: 0.001, batch_size: 32, optimizer: "adamw", epochs: 150, augmentation: false, num_heads: 3, num_layers: 12 },

    // Sentiment Analysis Project
    { runID: 13, learning_rate: 0.001, batch_size: 64, optimizer: "adam", epochs: 100, hidden_size: 128, num_layers: 2 },
    { runID: 14, learning_rate: 0.001, batch_size: 64, optimizer: "adam", epochs: 100, hidden_size: 256, num_layers: 2 },
    { runID: 15, learning_rate: 0.0001, batch_size: 64, optimizer: "adamw", epochs: 100, hidden_size: 128, num_layers: 4, num_heads: 4 },
    { runID: 16, learning_rate: 0.0001, batch_size: 64, optimizer: "adamw", epochs: 100, hidden_size: 128, num_layers: 8, num_heads: 4 },
    { runID: 17, learning_rate: 0.0001, batch_size: 64, optimizer: "adamw", epochs: 100, hidden_size: 128, state_size: 64, num_layers: 4 },
    { runID: 18, learning_rate: 0.0001, batch_size: 64, optimizer: "adamw", epochs: 100, hidden_size: 256, state_size: 64, num_layers: 4 },

    // News Classification Project
    { runID: 19, learning_rate: 0.001, batch_size: 64, optimizer: "adam", epochs: 100, hidden_size: 128, num_layers: 2 },
    { runID: 20, learning_rate: 0.001, batch_size: 64, optimizer: "adam", epochs: 100, hidden_size: 512, num_layers: 2 },
    { runID: 21, learning_rate: 0.0001, batch_size: 64, optimizer: "adamw", epochs: 100, hidden_size: 128, num_layers: 4, num_heads: 4 },
    { runID: 22, learning_rate: 0.0001, batch_size: 64, optimizer: "adamw", epochs: 100, hidden_size: 128, num_layers: 8, num_heads: 4 },
    { runID: 23, learning_rate: 0.0001, batch_size: 64, optimizer: "adamw", epochs: 100, hidden_size: 128, state_size: 64, num_layers: 4 },
    { runID: 24, learning_rate: 0.0001, batch_size: 64, optimizer: "adamw", epochs: 100, hidden_size: 128, state_size: 64, num_layers: 8 }
])

// Index by runID in ascending order
db.hyperparameters.createIndex(
    { runID: 1 },
    { unique: true }
)


db.createCollection("metrics");

// runID, recorded steps, initial loss, final training loss, final validation loss
const runMetrics =
[
    // Project 1
    [1, 100, 2.30, 0.23, 0.42],
    [2, 100, 2.30, 0.16, 0.33],
    [3, 100, 2.30, 0.20, 0.38],
    [4, 100, 2.30, 0.28, 0.46],
    [5, 100, 2.30, 0.14, 0.29],
    [6,  20, 2.30, 1.42, 1.61],

    // Project 2
    [7,  100, 4.60, 0.82, 1.42],
    [8,  100, 4.60, 0.71, 1.23],
    [9,  150, 4.60, 0.58, 1.12],
    [10, 100, 4.60, 0.77, 1.36],
    [11, 100, 4.60, 0.60, 1.08],
    [12,  60, 4.60, 1.36, 1.78],

    // Project 3
    [13, 100, 0.69, 0.31, 0.41],
    [14, 100, 0.69, 0.26, 0.36],
    [15, 100, 0.69, 0.20, 0.29],
    [16, 100, 0.69, 0.16, 0.25],
    [17, 100, 0.69, 0.18, 0.27],
    [18, 100, 0.69, 0.13, 0.22],

    // Project 4
    [19, 100, 1.39, 0.23, 0.34],
    [20, 100, 1.39, 0.19, 0.29],
    [21, 100, 1.39, 0.14, 0.24],
    [22,  30, 1.39, 0.87, 1.02],
    [23, 100, 1.39, 0.11, 0.20],
    [24,   0, 1.39, null, null]
]

const documents = [];

for (const [runID, steps, initialLoss, finalTrainLoss, finalValLoss] of runMetrics) {
    for (let step = 1; step <= steps; step++) {
        const progress = (step - 1) / Math.max(1, steps - 1);

        documents.push({
            runID: runID,
            step: step,
            train_loss: initialLoss * Math.pow(finalTrainLoss / initialLoss, progress),
            val_loss: initialLoss * Math.pow(finalValLoss / initialLoss, progress)
        });
    }
}

db.metrics.insertMany(documents);

// Index by runID first, then by step in ascending order
db.metrics.createIndex(
    { runID: 1, step: 1 },
    { unique: true }
)