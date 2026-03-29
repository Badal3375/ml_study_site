from django.shortcuts import render

ALGORITHMS = [
    {
        "id": "linear-regression",
        "name": "Linear Regression",
        "category": "Supervised",
        "icon": "📈",
        "tagline": "Predict continuous values",
        "description": "Linear Regression models the relationship between a dependent variable and one or more independent variables by fitting a linear equation. It finds the best-fit line that minimizes the sum of squared residuals.",
        "formula": "y = β₀ + β₁x₁ + β₂x₂ + ... + ε",
        "use_cases": ["House price prediction", "Sales forecasting", "Risk assessment"],
        "pros": ["Simple and interpretable", "Fast training", "No hyperparameters"],
        "cons": ["Assumes linearity", "Sensitive to outliers", "Can underfit complex data"],
        "complexity": "O(n·d²)",
    },
    {
        "id": "logistic-regression",
        "name": "Logistic Regression",
        "category": "Supervised",
        "icon": "🔀",
        "tagline": "Binary classification powerhouse",
        "description": "Logistic Regression uses the sigmoid function to model the probability of a binary outcome. Despite its name, it's a classification algorithm that outputs probabilities between 0 and 1.",
        "formula": "P(y=1) = 1 / (1 + e^(-z))",
        "use_cases": ["Spam detection", "Disease diagnosis", "Credit scoring"],
        "pros": ["Probabilistic output", "Regularization support", "Interpretable coefficients"],
        "cons": ["Linear decision boundary", "Struggles with non-linear data", "Assumes independence"],
        "complexity": "O(n·d)",
    },
    {
        "id": "decision-tree",
        "name": "Decision Tree",
        "category": "Supervised",
        "icon": "🌳",
        "tagline": "Intuitive rule-based learning",
        "description": "Decision Trees split data recursively based on feature values to form a tree structure. Each internal node is a test on a feature, each branch is an outcome, and each leaf is a class label or value.",
        "formula": "Gini = 1 - Σ pᵢ²",
        "use_cases": ["Customer segmentation", "Medical diagnosis", "Feature selection"],
        "pros": ["Highly interpretable", "No normalization needed", "Handles mixed data types"],
        "cons": ["Prone to overfitting", "Unstable with small data changes", "Biased with imbalanced data"],
        "complexity": "O(n·d·log n)",
    },
    {
        "id": "random-forest",
        "name": "Random Forest",
        "category": "Ensemble",
        "icon": "🌲",
        "tagline": "Wisdom of many trees",
        "description": "Random Forest builds multiple decision trees using bootstrap sampling and feature randomness, then aggregates their predictions. This ensemble approach reduces variance and improves generalization.",
        "formula": "ŷ = mode(T₁(x), T₂(x), ..., Tₙ(x))",
        "use_cases": ["Stock prediction", "Image classification", "Fraud detection"],
        "pros": ["Handles overfitting", "Feature importance", "Robust to outliers"],
        "cons": ["Less interpretable", "Computationally expensive", "High memory usage"],
        "complexity": "O(n·d·log n·k)",
    },
    {
        "id": "svm",
        "name": "Support Vector Machine",
        "category": "Supervised",
        "icon": "⚡",
        "tagline": "Maximum margin classifier",
        "description": "SVMs find the optimal hyperplane that maximizes the margin between classes. Using kernel tricks, they can efficiently handle non-linear classification in high-dimensional spaces.",
        "formula": "min ½||w||² s.t. yᵢ(w·xᵢ+b) ≥ 1",
        "use_cases": ["Text classification", "Image recognition", "Bioinformatics"],
        "pros": ["Effective in high dimensions", "Kernel flexibility", "Memory efficient"],
        "cons": ["Slow on large datasets", "Hard to tune", "No probability output by default"],
        "complexity": "O(n²·d) to O(n³·d)",
    },
    {
        "id": "knn",
        "name": "K-Nearest Neighbors",
        "category": "Supervised",
        "icon": "🎯",
        "tagline": "Similarity-based classification",
        "description": "KNN classifies data points based on the majority class among their K nearest neighbors in feature space. It's a lazy learner — no training phase, all computation happens at prediction time.",
        "formula": "ŷ = mode(y_k1, y_k2, ..., y_kK)",
        "use_cases": ["Recommendation systems", "Anomaly detection", "Pattern recognition"],
        "pros": ["No training required", "Simple to understand", "Adapts to new data easily"],
        "cons": ["Slow at prediction time", "Sensitive to irrelevant features", "High memory usage"],
        "complexity": "O(n·d) per query",
    },
    {
        "id": "naive-bayes",
        "name": "Naive Bayes",
        "category": "Supervised",
        "icon": "🧮",
        "tagline": "Probabilistic Bayes classifier",
        "description": "Naive Bayes applies Bayes' theorem with the 'naive' assumption of feature independence. Despite this strong assumption, it performs surprisingly well for text classification and real-time prediction.",
        "formula": "P(y|X) = P(X|y)·P(y) / P(X)",
        "use_cases": ["Spam filtering", "Sentiment analysis", "Document classification"],
        "pros": ["Very fast training", "Works well with small data", "Handles high dimensions"],
        "cons": ["Independence assumption rarely holds", "Poor probability estimates", "Zero-frequency problem"],
        "complexity": "O(n·d)",
    },
    {
        "id": "kmeans",
        "name": "K-Means Clustering",
        "category": "Unsupervised",
        "icon": "🔵",
        "tagline": "Partition-based clustering",
        "description": "K-Means partitions data into K clusters by iteratively assigning each point to the nearest centroid and updating centroids. It minimizes within-cluster variance to find compact, well-separated clusters.",
        "formula": "J = Σₖ Σᵢ∈Cₖ ||xᵢ - μₖ||²",
        "use_cases": ["Customer segmentation", "Image compression", "Document clustering"],
        "pros": ["Simple and scalable", "Works well on spherical clusters", "Easy to implement"],
        "cons": ["Must specify K", "Sensitive to initialization", "Assumes spherical clusters"],
        "complexity": "O(n·k·d·i)",
    },
    {
        "id": "gradient-boosting",
        "name": "Gradient Boosting",
        "category": "Ensemble",
        "icon": "🚀",
        "tagline": "Sequential error correction",
        "description": "Gradient Boosting builds models sequentially where each new model corrects the errors of the previous one. It fits new models to the residual errors using gradient descent in function space.",
        "formula": "Fₘ(x) = Fₘ₋₁(x) + η·hₘ(x)",
        "use_cases": ["Kaggle competitions", "Search ranking", "Financial modeling"],
        "pros": ["State-of-the-art accuracy", "Handles mixed feature types", "Feature importance"],
        "cons": ["Prone to overfitting", "Many hyperparameters", "Slow to train"],
        "complexity": "O(n·d·log n·k)",
    },
    {
        "id": "neural-network",
        "name": "Neural Networks",
        "category": "Deep Learning",
        "icon": "🧠",
        "tagline": "Biologically inspired learning",
        "description": "Artificial Neural Networks consist of layers of interconnected neurons. They learn complex patterns through forward propagation and backpropagation, adjusting weights to minimize loss functions.",
        "formula": "a = σ(Wx + b)",
        "use_cases": ["Image recognition", "NLP", "Game playing"],
        "pros": ["Universal approximator", "Automatic feature extraction", "Scales with data"],
        "cons": ["Black box", "Needs large data", "Computationally intensive"],
        "complexity": "O(n·d·h·e)",
    },
    {
        "id": "pca",
        "name": "Principal Component Analysis",
        "category": "Unsupervised",
        "icon": "📊",
        "tagline": "Dimensionality reduction master",
        "description": "PCA transforms data into a new coordinate system by finding principal components — directions of maximum variance. It reduces dimensionality while preserving as much variance as possible.",
        "formula": "Z = X·W where W = eigenvectors(Σ)",
        "use_cases": ["Dimensionality reduction", "Visualization", "Noise reduction"],
        "pros": ["Reduces overfitting", "Removes correlated features", "Speeds up algorithms"],
        "cons": ["Loses interpretability", "Assumes linear relationships", "Sensitive to scaling"],
        "complexity": "O(min(n²·d, n·d²))",
    },
    {
        "id": "dbscan",
        "name": "DBSCAN",
        "category": "Unsupervised",
        "icon": "🔴",
        "tagline": "Density-based anomaly detection",
        "description": "DBSCAN groups together points that are closely packed and marks low-density points as outliers. It can find clusters of arbitrary shapes without specifying the number of clusters beforehand.",
        "formula": "N_ε(p) = {q ∈ D | dist(p,q) ≤ ε}",
        "use_cases": ["Anomaly detection", "Geospatial clustering", "Noise filtering"],
        "pros": ["No need to specify clusters", "Finds arbitrary shapes", "Identifies outliers"],
        "cons": ["Struggles with varying density", "Sensitive to ε and minPts", "Memory intensive"],
        "complexity": "O(n·log n) with spatial indexing",
    },
]

METRICS = [
    {
        "id": "accuracy",
        "name": "Accuracy",
        "category": "Classification",
        "icon": "🎯",
        "color": "#00d4ff",
        "description": "Accuracy measures the proportion of correctly classified instances out of all instances. It's the most intuitive metric but can be misleading with imbalanced datasets.",
        "formula": "Accuracy = (TP + TN) / (TP + TN + FP + FN)",
        "when_to_use": "Use when classes are balanced and all errors are equally costly.",
        "pitfall": "Misleading on imbalanced datasets — a model predicting all negatives gets 99% accuracy if 99% of data is negative.",
        "example": "Out of 100 predictions, 90 correct → Accuracy = 90%",
    },
    {
        "id": "precision",
        "name": "Precision",
        "category": "Classification",
        "icon": "🔬",
        "color": "#ff6b6b",
        "description": "Precision measures what fraction of positive predictions are actually correct. It answers: Of all the things predicted as positive, how many were truly positive?",
        "formula": "Precision = TP / (TP + FP)",
        "when_to_use": "Use when false positives are costly (e.g., spam detection — don't mark legit emails as spam).",
        "pitfall": "A model that predicts very few positives can have high precision but miss many true positives.",
        "example": "Predicted 50 spam, 45 were actually spam → Precision = 90%",
    },
    {
        "id": "recall",
        "name": "Recall (Sensitivity)",
        "category": "Classification",
        "icon": "🔭",
        "color": "#ffd93d",
        "description": "Recall measures what fraction of actual positives were correctly identified. Also called Sensitivity or True Positive Rate. It answers: Of all the truly positive cases, how many were caught?",
        "formula": "Recall = TP / (TP + FN)",
        "when_to_use": "Use when false negatives are costly (e.g., cancer detection — don't miss real cases).",
        "pitfall": "Predicting everything as positive gives 100% recall but terrible precision.",
        "example": "100 actual spam emails, caught 80 → Recall = 80%",
    },
    {
        "id": "f1-score",
        "name": "F1 Score",
        "category": "Classification",
        "icon": "⚖️",
        "color": "#6bcb77",
        "description": "F1 Score is the harmonic mean of Precision and Recall. It balances both metrics and is especially useful when dealing with imbalanced classes where you need both high precision and recall.",
        "formula": "F1 = 2 × (Precision × Recall) / (Precision + Recall)",
        "when_to_use": "Use when you need a balance between precision and recall, especially with imbalanced datasets.",
        "pitfall": "Doesn't account for true negatives — less meaningful when TNs are important.",
        "example": "Precision=0.8, Recall=0.6 → F1 = 2×(0.8×0.6)/(0.8+0.6) = 0.686",
    },
    {
        "id": "z-score",
        "name": "Z-Score",
        "category": "Statistical",
        "icon": "📐",
        "color": "#c77dff",
        "description": "Z-Score standardizes a value by measuring how many standard deviations it is from the mean. It enables comparison across different scales and is fundamental in anomaly detection and hypothesis testing.",
        "formula": "Z = (x - μ) / σ",
        "when_to_use": "Use for normalization, outlier detection, and comparing values across different distributions.",
        "pitfall": "Assumes normal distribution; less meaningful for skewed data.",
        "example": "If mean=50, std=10, value=70 → Z = (70-50)/10 = 2.0 (2 standard deviations above mean)",
    },
    {
        "id": "roc",
        "name": "ROC Curve",
        "category": "Classification",
        "icon": "📉",
        "color": "#ff9a3c",
        "description": "ROC (Receiver Operating Characteristic) Curve plots True Positive Rate vs False Positive Rate at various threshold settings. It visualizes the trade-off between sensitivity and specificity across all thresholds.",
        "formula": "TPR = TP/(TP+FN), FPR = FP/(FP+TN)",
        "when_to_use": "Use to compare classifiers and choose optimal threshold for your use case.",
        "pitfall": "Can be overly optimistic with heavily imbalanced datasets — use Precision-Recall curve instead.",
        "example": "A model at 0.5 threshold: TPR=0.8, FPR=0.2 forms one point on the ROC curve",
    },
    {
        "id": "auc",
        "name": "AUC-ROC",
        "category": "Classification",
        "icon": "📏",
        "color": "#4cc9f0",
        "description": "AUC (Area Under the ROC Curve) quantifies the overall ability of a model to discriminate between positive and negative classes. A score of 1.0 means perfect classification; 0.5 means random guessing.",
        "formula": "AUC = ∫₀¹ TPR(FPR) d(FPR)",
        "when_to_use": "Use to compare models regardless of classification threshold.",
        "pitfall": "AUC doesn't tell you about performance at a specific threshold — combine with precision/recall analysis.",
        "example": "AUC=0.95 means the model correctly ranks a random positive above a random negative 95% of the time",
    },
    {
        "id": "confusion-matrix",
        "name": "Confusion Matrix",
        "category": "Classification",
        "icon": "🗂️",
        "color": "#f72585",
        "description": "A Confusion Matrix is a table that visualizes model performance by showing TP, TN, FP, and FN counts. It's the foundation for computing all other classification metrics and reveals specific error patterns.",
        "formula": "Matrix: [[TN, FP], [FN, TP]]",
        "when_to_use": "Always use as a starting point for understanding classification model errors.",
        "pitfall": "Hard to interpret with many classes — consider normalized versions.",
        "example": "[[90,10],[5,95]] means 90 TN, 10 FP, 5 FN, 95 TP out of 200 predictions",
    },
    {
        "id": "mse",
        "name": "MSE and RMSE",
        "category": "Regression",
        "icon": "📊",
        "color": "#f4a261",
        "description": "Mean Squared Error averages the squared differences between predictions and actual values. RMSE is its square root, returning the error in original units. Both penalize large errors more heavily than small ones.",
        "formula": "MSE = (1/n)Σ(yᵢ - ŷᵢ)², RMSE = √MSE",
        "when_to_use": "Use when large errors are particularly undesirable — the squaring penalizes outliers.",
        "pitfall": "Sensitive to outliers; if outliers exist, consider MAE instead.",
        "example": "Predictions [2,4,6], Actual [1,4,7] → MSE = (1+0+1)/3 = 0.667",
    },
    {
        "id": "r-squared",
        "name": "R² Score",
        "category": "Regression",
        "icon": "🔢",
        "color": "#52b788",
        "description": "R² (Coefficient of Determination) measures how much variance in the target variable is explained by the model. An R² of 1.0 means perfect prediction; 0 means the model is no better than predicting the mean.",
        "formula": "R² = 1 - SS_res/SS_tot = 1 - Σ(yᵢ-ŷᵢ)²/Σ(yᵢ-ȳ)²",
        "when_to_use": "Use to communicate how well a regression model fits the data to non-technical stakeholders.",
        "pitfall": "R² always increases when adding more features — use Adjusted R² instead.",
        "example": "R²=0.85 means the model explains 85% of the variance in house prices",
    },
]


def home(request):
    categories = {}
    for alg in ALGORITHMS:
        cat = alg["category"]
        categories.setdefault(cat, []).append(alg)
    metric_categories = {}
    for m in METRICS:
        cat = m["category"]
        metric_categories.setdefault(cat, []).append(m)
    context = {
        "algorithms": ALGORITHMS,
        "metrics": METRICS,
        "categories": categories,
        "metric_categories": metric_categories,
        "algo_count": len(ALGORITHMS),
        "metric_count": len(METRICS),
    }
    return render(request, "mlsite/home.html", context)


def algorithm_detail(request, algo_id):
    algo = next((a for a in ALGORITHMS if a["id"] == algo_id), None)
    if not algo:
        from django.http import Http404
        raise Http404("Algorithm not found")
    return render(request, "mlsite/algorithm_detail.html", {"algo": algo, "algorithms": ALGORITHMS})


def metric_detail(request, metric_id):
    metric = next((m for m in METRICS if m["id"] == metric_id), None)
    if not metric:
        from django.http import Http404
        raise Http404("Metric not found")
    return render(request, "mlsite/metric_detail.html", {"metric": metric, "metrics": METRICS})


def algorithms_page(request):
    categories = {}
    for alg in ALGORITHMS:
        cat = alg["category"]
        categories.setdefault(cat, []).append(alg)
    return render(request, "mlsite/algorithms.html", {"algorithms": ALGORITHMS, "categories": categories})


def metrics_page(request):
    metric_categories = {}
    for m in METRICS:
        cat = m["category"]
        metric_categories.setdefault(cat, []).append(m)
    return render(request, "mlsite/metrics.html", {"metrics": METRICS, "metric_categories": metric_categories})
