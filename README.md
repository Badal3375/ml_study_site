Author :
Badal Singh 


Email_id == singh.badal3375@gmail.com




# 🧠 ML Study Hub

> A comprehensive Machine Learning study reference website built with **Django** — covering 12 algorithms and 10 evaluation metrics with detailed explanations, formulas, use cases, and pitfalls.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Running the App](#running-the-app)
- [Pages & URLs](#pages--urls)
- [Algorithms Covered](#algorithms-covered)
- [Evaluation Metrics Covered](#evaluation-metrics-covered)
- [Screenshots](#screenshots)
- [Customization](#customization)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

**ML Study Hub** is a static-data Django web application designed as a study reference for machine learning students and practitioners. It provides structured, easy-to-browse content on algorithms and model evaluation metrics — all served through a clean, dark-themed responsive UI.

No database required. All content is stored directly in `core/views.py` as Python data structures, making it easy to extend and maintain.

---

## Features

- ✅ **12 ML Algorithms** — with descriptions, formulas, pros/cons, use cases, and complexity
- ✅ **10 Evaluation Metrics** — including Accuracy, Precision, Recall, F1, Z-Score, ROC, AUC, and more
- ✅ **Category Filtering** — Supervised, Unsupervised, Ensemble, Deep Learning
- ✅ **Detail Pages** — dedicated page for every algorithm and metric
- ✅ **Dark Hacker UI** — Space Mono + Syne fonts, cyan/purple palette
- ✅ **Fully Responsive** — works on desktop, tablet, and mobile
- ✅ **No Database Needed** — zero migrations, runs instantly
- ✅ **Easy to Extend** — add algorithms/metrics by editing one Python file

---

## Tech Stack

| Layer       | Technology          |
|-------------|---------------------|
| Backend     | Python 3.x + Django 4.x |
| Templating  | Django Templates (Jinja-style) |
| Styling     | Pure CSS (no frameworks) |
| Fonts       | Google Fonts (Space Mono, Syne) |
| Database    | None (data in Python) |

---

## Project Structure

```
ml_study_site/
│
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── mlsite/                     # Django project config
│   ├── __init__.py
│   ├── settings.py             # App settings
│   ├── urls.py                 # Root URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── core/                       # Main app
│   ├── __init__.py
│   ├── apps.py
│   ├── urls.py                 # App URL patterns
│   ├── views.py                # ⭐ All data + view logic lives here
│   ├── models.py               # (unused — no DB)
│   └── migrations/
│
├── templates/
│   └── mlsite/
│       ├── base.html           # Base layout (nav, footer, CSS variables)
│       ├── home.html           # Landing page
│       ├── algorithms.html     # All algorithms listing
│       ├── algorithm_detail.html  # Single algorithm page
│       ├── metrics.html        # All metrics listing
│       └── metric_detail.html  # Single metric page
│
└── static/                     # Static assets folder (extendable)
```

---

## Prerequisites

Make sure you have the following installed:

- **Python 3.8+** — [Download](https://www.python.org/downloads/)
- **pip** — comes with Python

Check your versions:
```bash
python --version
pip --version
```

---

## Installation & Setup

### 1. Unzip the project

```bash
unzip ml_study_hub.zip
cd ml_study_site
```

### 2. (Optional) Create a virtual environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the App

```bash
python manage.py runserver
```

Then open your browser and visit:

```
http://127.0.0.1:8000
```

To run on a different port:
```bash
python manage.py runserver 8080
```

To allow access from other devices on your network:
```bash
python manage.py runserver 0.0.0.0:8000
```

---

## Pages & URLs

| URL | Page | Description |
|-----|------|-------------|
| `/` | Home | Hero section + overview of all algorithms and metrics |
| `/algorithms/` | Algorithms | All 12 algorithms grouped by category |
| `/algorithms/<id>/` | Algorithm Detail | Full detail page for a single algorithm |
| `/metrics/` | Metrics | All 10 evaluation metrics grouped by type |
| `/metrics/<id>/` | Metric Detail | Full detail page for a single metric |

### Example URLs

```
http://127.0.0.1:8000/algorithms/random-forest/
http://127.0.0.1:8000/algorithms/neural-network/
http://127.0.0.1:8000/metrics/f1-score/
http://127.0.0.1:8000/metrics/roc/
```

---

## Algorithms Covered

| # | Algorithm | Category | Key Formula |
|---|-----------|----------|-------------|
| 1 | Linear Regression | Supervised | y = β₀ + β₁x₁ + ... + ε |
| 2 | Logistic Regression | Supervised | P(y=1) = 1/(1+e^(-z)) |
| 3 | Decision Tree | Supervised | Gini = 1 − Σ pᵢ² |
| 4 | Random Forest | Ensemble | ŷ = mode(T₁(x)...Tₙ(x)) |
| 5 | Support Vector Machine | Supervised | min ½\|\|w\|\|² |
| 6 | K-Nearest Neighbors | Supervised | ŷ = mode(k neighbors) |
| 7 | Naive Bayes | Supervised | P(y\|X) = P(X\|y)·P(y)/P(X) |
| 8 | K-Means Clustering | Unsupervised | J = Σ \|\|xᵢ − μₖ\|\|² |
| 9 | Gradient Boosting | Ensemble | Fₘ(x) = Fₘ₋₁(x) + η·hₘ(x) |
| 10 | Neural Networks | Deep Learning | a = σ(Wx + b) |
| 11 | PCA | Unsupervised | Z = X·W (eigenvectors) |
| 12 | DBSCAN | Unsupervised | N_ε(p) = {q : dist(p,q) ≤ ε} |

---

## Evaluation Metrics Covered

| # | Metric | Category | Formula |
|---|--------|----------|---------|
| 1 | Accuracy | Classification | (TP+TN)/(TP+TN+FP+FN) |
| 2 | Precision | Classification | TP/(TP+FP) |
| 3 | Recall (Sensitivity) | Classification | TP/(TP+FN) |
| 4 | F1 Score | Classification | 2×(P×R)/(P+R) |
| 5 | Z-Score | Statistical | (x − μ) / σ |
| 6 | ROC Curve | Classification | TPR vs FPR plot |
| 7 | AUC-ROC | Classification | ∫ TPR d(FPR) |
| 8 | Confusion Matrix | Classification | [[TN,FP],[FN,TP]] |
| 9 | MSE / RMSE | Regression | (1/n)Σ(yᵢ−ŷᵢ)² |
| 10 | R² Score | Regression | 1 − SS_res/SS_tot |

---

## Customization

### Adding a New Algorithm

Open `core/views.py` and add a new dictionary to the `ALGORITHMS` list:

```python
{
    "id": "adaboost",               # URL slug
    "name": "AdaBoost",
    "category": "Ensemble",         # Supervised | Ensemble | Unsupervised | Deep Learning
    "icon": "🔁",
    "tagline": "Adaptive boosting classifier",
    "description": "AdaBoost combines weak classifiers...",
    "formula": "F(x) = Σ αₜhₜ(x)",
    "use_cases": ["Face detection", "Text classification"],
    "pros": ["Resistant to overfitting", "Simple to implement"],
    "cons": ["Sensitive to noisy data", "Slow with large datasets"],
    "complexity": "O(n·d·T)",
},
```

### Adding a New Metric

Add a new dictionary to the `METRICS` list in the same file:

```python
{
    "id": "log-loss",
    "name": "Log Loss",
    "category": "Classification",   # Classification | Regression | Statistical
    "icon": "📉",
    "color": "#e879f9",
    "description": "Log Loss penalizes confident wrong predictions...",
    "formula": "−(1/n) Σ [yᵢ log(ŷᵢ) + (1−yᵢ)log(1−ŷᵢ)]",
    "when_to_use": "Use when you need probability calibration.",
    "pitfall": "Undefined when predicted probability is exactly 0 or 1.",
    "example": "Predicted 0.9 for a true positive → low loss. Predicted 0.1 → high loss.",
},
```

### Changing the Theme

Edit the CSS variables in `templates/mlsite/base.html`:

```css
:root {
    --bg: #070b14;        /* main background */
    --accent: #00e5ff;    /* primary highlight color */
    --accent2: #7c3aed;   /* secondary highlight */
    --text: #e2eaf5;      /* body text */
}
```

---

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/add-transformer`
3. Commit your changes: `git commit -m "Add Transformer algorithm"`
4. Push and open a Pull Request

---

## License

This project is open source and available under the [MIT License](https://opensource.org/licenses/MIT).

---

<p align="center">Built with Django · Dark Mode · No Database Required</p>
