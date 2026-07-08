# Iris Flower Classification Project

## 1. Project Overview
A machine learning project that classifies Iris flowers into three distinct species (Setosa, Versicolor, Virginica) based on four morphological features: sepal length, sepal width, petal length, and petal width. 

## 2. Project Directory Structure

    ```text
    ├── artifacts/
    │   └── iris_classifier.pkl            # Trained model
    ├── notebooks/
    │   └── Decision Tree Classifier.ipynb # Data exploration and training script
    ├── .gitignore                         # Files to exclude from Git tracking
    ├── app.py                             # Deployment / user interface entry point
    ├── README.md                          # Project report
    └── requirements.txt                   # Python package dependencies
    ```

## 3. Dataset Characteristics
* Source: UCI Machine Learning Repository (Loaded via Scikit-Learn)
* Total Samples: 150 (Balanced - 50 samples per class)
* Features: Sepal Length, Sepal Width, Petal Length, Petal Width
* Target Classes: 0: Iris-setosa, 1: Iris-versicolor, 2: Iris-virginica

## 4. Methodology & Model Training
* Algorithm Used: Decision Tree Classifier
* Data Splitting: Train-test split (80% training, 20% testing)
* Evaluation Metrics: Accuracy, Precision, Recall, and F1-Score achieved during testing.

## 5. How to Run Locally

### Prerequisites
Make sure you have Miniconda/Anaconda installed.

### Installation Steps
1. Clone the repository:
   ```bash
   git clone <your-github-repo-link>
   cd "Iris Flower Classification"

2. Install dependencies:
   ```bash
   pip install -r requirements.txt

3. Run the application:
   ```bash
   streamlit run app.py