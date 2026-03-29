# ML Study Hub — Django Website

A comprehensive machine learning study reference built with Django.

## Features
- 12 ML Algorithms with detailed explanations
- 10 Evaluation Metrics (Accuracy, Precision, Recall, F1, Z-Score, ROC, AUC, and more)
- Beautiful dark-themed UI
- Fully responsive design

## Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the development server
python manage.py runserver

# 3. Open browser at:
http://127.0.0.1:8000
```

## Pages
- `/` — Home page with all algorithms & metrics overview
- `/algorithms/` — All 12 algorithms listed by category
- `/algorithms/<id>/` — Detailed algorithm page
- `/metrics/` — All 10 evaluation metrics
- `/metrics/<id>/` — Detailed metric page

## Algorithms Covered
Linear Regression, Logistic Regression, Decision Tree, Random Forest,
SVM, KNN, Naive Bayes, K-Means, Gradient Boosting, Neural Networks, PCA, DBSCAN

## Metrics Covered
Accuracy, Precision, Recall, F1 Score, Z-Score, ROC Curve, AUC-ROC,
Confusion Matrix, MSE/RMSE, R² Score
