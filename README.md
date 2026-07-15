# 🏋️ Fitbit: Calorie Burn Prediction & Workout Pattern Clustering

## 📌 Project Overview

This project uses Machine Learning techniques to:

- 🔥 Predict calories burned during a workout session.
- 📊 Group users into workout patterns using K-Means Clustering.

The application is built using **Python**, **Scikit-learn** and **Streamlit**.

---

## 🎯 Problem Statement

Modern fitness applications require accurate calorie prediction and workout pattern analysis.

This project provides:

- Calorie Burn Prediction using Regression models.
- Workout Pattern Clustering using K-Means.
- PCA visualization for cluster analysis.

---

## 🚀 Features

### 🔥 Calories Burn Prediction

- User-friendly Streamlit interface
- Predict calories burned
- Uses Random Forest Regressor

### 📊 Workout Pattern Clustering

- Predict user's workout cluster
- PCA visualization
- Cluster interpretation

---

## 📂 Dataset Features

- Age
- Gender
- Weight
- Height
- Max BPM
- Avg BPM
- Resting BPM
- Session Duration
- Fat Percentage
- Water Intake
- Workout Frequency
- Experience Level
- BMI
- Base MET
- HR Intensity
- Effective MET
- Calories Burned (Target)

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Seaborn
- Joblib

---

## 🤖 Machine Learning Models

### Regression

- Linear Regression
- Ridge Regression
- Lasso Regression
- K-Nearest Neighbors Regressor
- Decision Tree Regressor
- Random Forest Regressor
- Support Vector Regressor
- XGBoost Regressor

### Clustering

- K-Means Clustering
- PCA

---

## 📊 Evaluation Metrics

### Regression

- MAE
- RMSE
- R² Score

### Clustering

- Silhouette Score

---

## 📁 Project Structure

```
FITBIT PROJECT
|
|__ data
|   |__ final_data.csv
|   |__ cluster_summary.csv
|   |__ model_results1.csv
|   |__ pca_data1.csv
|   |__ random_forest.pkl
|   |__ scaler.pkl
|   |__ cluster_scaler.pkl
|   |__ gender_encoder.pkl
|   |__ workout_encoder.pkl
|   |__ kmeans.pkl
|   |__ pca.pkl
|
|__ images
|   |__ Actual_vs_Predicted.png
|   |__ Clustering_Elbow.png
|   |__ Clustering_Silhouette_Scores.png
|   |__ Feature_Importance.png
|   |__ Regression_Model_Comparison.png
|   |__ Workout_pattern_clusters.png
|
|__ preprocessing.ipynb
|__ regression_models.ipynb
|__ clustering.ipynb
|__ streamlit.py
|__ README.md


```

## 📈 Results

- Random Forest achieved the best regression performance.
- K-Means identified meaningful workout patterns.
- PCA was used to visualize clusters.

