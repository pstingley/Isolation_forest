# isolation_forest.py
# An Isolation Forest detects anomalies by measuring how quickly points are isolated, rather than
# calculating densities or distances. This makes it efficient and well-suited for high-dimensional
# data and large datasets.

import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
from sklearn.datasets import make_blobs

# Step 1: Generate synthetic data with outliers
# Generate normal data (clustered)
n_samples = 300
centers = [[0, 0], [5, 5]]
cluster_std = [1.0, 1.0]
X, _ = make_blobs(n_samples=n_samples, centers=centers, cluster_std=cluster_std, random_state=42)

# Add some random outliers
n_outliers = 20
X_outliers = np.random.uniform(low=-6, high=10, size=(n_outliers, 2))
X = np.concatenate([X, X_outliers], axis=0)

# Step 2: Fit the Isolation Forest model
# Define and train the model
iso_forest = IsolationForest(contamination=0.1, random_state=42)
y_pred = iso_forest.fit_predict(X)

# The model assigns -1 for outliers and 1 for inliers
inliers = X[y_pred == 1]
outliers = X[y_pred == -1]

# Step 3: Visualization
plt.figure(figsize=(10, 6))

# Plot inliers
plt.scatter(inliers[:, 0], inliers[:, 1], c='blue', label="Inliers", edgecolor='k', s=50)
# Plot outliers
plt.scatter(outliers[:, 0], outliers[:, 1], c='red', label="Outliers", edgecolor='k', s=50)
plt.title("Isolation Forest - Anomaly Detection")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()
