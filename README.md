# Isolation_forest

**Author:** Patrick Stingley  
**Repo:** Isolation_forest

---

## Overview

This repository provides an example of how to use the [Isolation Forest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html) algorithm for anomaly (outlier) detection in Python, along with a utility script for automatically creating GitHub repositories and generating professional README files using OpenAI's API.

---

## What does this do?

- **`isolation_forest.py`:** Demonstrates how to generate synthetic data (including outliers), fit an Isolation Forest model, detect anomalies, and visually plot inliers and outliers.
- **`create_github_repo.py`:** Automates repository creation from your project folder, handles large files, ensures GitHub authentication, and generates a professional README file using OpenAI.

---

## Simple Explanation

- **Isolation Forest:** An efficient algorithm to automatically detect unusual data points (outliers) by recursively splitting data and identifying those that are isolated quickly. Fast, scalable, and useful for high-dimensional or large datasets.
- **Repo Automation Script:** Streamlines the workflow for uploading your code to GitHub by handling CLI authentication, repository setup, large file checks, and documentation.

---

## Usage Idea

- **Anomaly Detection Practice:** Use `isolation_forest.py` as a starting point for experimenting with outlier detection on your own datasets.
- **Automation for Developers:** Use `create_github_repo.py` to bootstrap your development projects into version control with a professional README and proper file management.

---

## Files Summary

### `isolation_forest.py`
- **Purpose:**  
  Demonstrates generating clusters of 2D synthetic data, adding outliers, applying an Isolation Forest to detect anomalies, and visualizing the results with color-coded plots.
- **Key features:**
  - Uses `sklearn.datasets.make_blobs` for sample data.
  - Adds synthetic outliers.
  - Fits an `IsolationForest` model with set contamination rate.
  - Labels and visualizes inliers (blue) and outliers (red) in a scatter plot.

---

### `create_github_repo.py`
- **Purpose:**  
  Automates the process of initializing a git repository from your local folder, ensuring GitHub CLI and OpenAI are installed, handling large files via `.gitignore`, generating a professional `README.md`, and pushing to GitHub.
- **Key features:**
  - Checks for and installs required dependencies (`openai`, GitHub CLI).
  - Scans for large files and updates `.gitignore` if needed.
  - Generates a polished README using OpenAI's GPT models, summarizing the repo’s files and details.
  - Handles repo creation/linking, initial commit, and setting up remote/origin.
  - Fully interactive and informative terminal output.

---

## How to Use

### 1. **Isolation Forest Demo**
```bash
python isolation_forest.py
```
- You’ll see a plot displaying inliers and outliers.

### 2. **Create and Publish this Folder to GitHub**
```bash
python create_github_repo.py
```
- Follow the CLI prompts to set up your new repo.
- Requires [GitHub CLI](https://cli.github.com/) and an OpenAI API key (for README generation).

---

## Requirements

- Python 3.7+
- Libraries:
  - numpy
  - matplotlib
  - scikit-learn
  - [openai](https://pypi.org/project/openai/) (if using automation script)
  - GitHub CLI (`gh`)
- (Optionally) OpenAI API access for automatic README generation

---

## File List

- `isolation_forest.py` — Outlier detection demo and visualization
- `create_github_repo.py` — Repo automation and README generation tool

---

## License

[MIT License](LICENSE)

---

## Author

Patrick Stingley

---