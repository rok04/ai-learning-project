# Supervised Learning Project - Complete Guide

## Overview

This is a comprehensive educational project for learning supervised machine learning using Python. It includes implementations of multiple classification and regression algorithms, evaluation metrics, visualization tools, and Jupyter notebooks for interactive learning.

---

## Project Structure

```
supervised-learning-project/
├── main.py                 # Main entry point with example workflows
├── quickstart.py           # Quick start examples
├── run_tests.py           # Test suite runner
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md              # Detailed documentation
├── PROJECT_GUIDE.md       # This file
├── .gitignore             # Git ignore file
│
├── src/                   # Source code
│   ├── __init__.py        # Package initialization
│   ├── data_loader.py     # Data loading and preprocessing
│   ├── models.py          # Model implementations
│   ├── evaluation.py      # Evaluation metrics
│   └── utils.py           # Visualization utilities
│
├── notebooks/             # Jupyter notebooks
│   ├── 01_eda.ipynb       # Exploratory data analysis
│   ├── 02_classification.ipynb    # Classification tutorial
│   └── 03_regression.ipynb        # Regression tutorial
│
├── tests/                 # Unit tests
│   ├── __init__.py
│   ├── test_data_loader.py
│   └── test_models.py
│
├── data/                  # Data directory
│   ├── raw/               # Raw datasets
│   └── processed/         # Processed datasets
│
├── models/                # Saved model files
│   └── (trained models saved here)
│
├── results/               # Results and outputs
│   ├── metrics/           # Evaluation metrics
│   └── visualizations/    # Plot outputs
│
└── logs/                  # Log files
```

---

## Getting Started

### 1. Installation

```bash
# Clone or download the project
cd supervised-learning-project

# Install dependencies
pip install -r requirements.txt
```

### 2. Quick Start

Run quick examples immediately:

```bash
python quickstart.py
```

This will run classification, regression, and model comparison examples.

### 3. Main Script

Run the main script with different tasks:

```bash
# Run all examples
python main.py --task all

# Run only classification examples
python main.py --task classification

# Run only regression examples
python main.py --task regression

# Run hyperparameter tuning example
python main.py --task tuning
```

### 4. Jupyter Notebooks

Open and explore interactive notebooks:

```bash
jupyter notebook notebooks/
```

Then open:
- `01_eda.ipynb` - Learn about exploratory data analysis
- `02_classification.ipynb` - Learn classification algorithms
- `03_regression.ipynb` - Learn regression algorithms

### 5. Run Tests

Run the test suite:

```bash
python run_tests.py
```

Or run specific test files:

```bash
python tests/test_data_loader.py
python tests/test_models.py
```

---

## Module Documentation

### `src/data_loader.py`

**Purpose:** Load, preprocess, and split datasets

**Key Classes:**
- `DataLoader`: Main class for data operations

**Key Functions:**
- `load_iris_data()`: Load Iris classification dataset
- `load_housing_data()`: Load Boston Housing regression dataset
- `load_custom_csv(filepath, target_column)`: Load custom CSV data

**Example:**
```python
from src import load_iris_data, load_housing_data

# Load Iris dataset
X_train, X_test, y_train, y_test, features = load_iris_data()

# Load Housing dataset
X_train, X_test, y_train, y_test, features = load_housing_data()
```

### `src/models.py`

**Purpose:** Model implementations and training

**Key Classes:**
- `ClassificationModel`: Train and predict with classification algorithms
- `RegressionModel`: Train and predict with regression algorithms

**Supported Models:**

Classification:
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- Support Vector Machine (SVM)

Regression:
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Support Vector Regression (SVR)

**Example:**
```python
from src import ClassificationModel, RegressionModel

# Classification
clf = ClassificationModel('random_forest')
clf.train(X_train, y_train)
y_pred = clf.predict(X_test)

# Regression
reg = RegressionModel('linear_regression')
reg.train(X_train, y_train)
y_pred = reg.predict(X_test)
```

### `src/evaluation.py`

**Purpose:** Model evaluation and cross-validation

**Key Classes:**
- `ClassificationEvaluator`: Classification metrics
- `RegressionEvaluator`: Regression metrics
- `ModelComparator`: Compare multiple models

**Available Metrics:**

Classification:
- Accuracy, Precision, Recall, F1-Score
- Confusion Matrix, ROC Curve
- Cross-validation scores

Regression:
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score
- Cross-validation scores

**Example:**
```python
from src import ClassificationEvaluator, evaluate_classification_model

# Evaluate model
metrics = ClassificationEvaluator.evaluate(y_true, y_pred)

# Full evaluation with cross-validation
results = evaluate_classification_model(
    model, X_train, X_test, y_train, y_test, cv=5
)
```

### `src/utils.py`

**Purpose:** Visualization and utility functions

**Key Functions:**
- `plot_confusion_matrix()`: Visualize confusion matrix
- `plot_feature_importance()`: Show feature importance
- `plot_learning_curve()`: Plot learning curves
- `plot_residuals()`: Analyze residuals
- `plot_actual_vs_predicted()`: Compare predictions
- `compare_models_plot()`: Compare multiple models

**Example:**
```python
from src import plot_confusion_matrix, plot_feature_importance

# Plot confusion matrix
plot_confusion_matrix(y_true, y_pred)

# Plot feature importance
plot_feature_importance(importance_array, feature_names)
```

---

## Datasets

### Iris Dataset
- **Type:** Classification
- **Samples:** 150
- **Features:** 4 (sepal length, sepal width, petal length, petal width)
- **Classes:** 3 (setosa, versicolor, virginica)
- **Source:** sklearn.datasets

### Housing Dataset
- **Type:** Regression
- **Samples:** 506
- **Features:** 13 (crime rate, property tax, etc.)
- **Target:** Median home value
- **Source:** sklearn.datasets

---

## Learning Concepts

### Supervised Learning
- Learning from labeled data
- Two main types: Classification and Regression
- Split data into training and test sets
- Evaluate performance on unseen test data

### Classification
- Predict discrete categories/classes
- Common algorithms: Logistic Regression, Decision Trees, Random Forests, SVM
- Metrics: Accuracy, Precision, Recall, F1-Score

### Regression
- Predict continuous numerical values
- Common algorithms: Linear Regression, Decision Trees, Random Forests, SVR
- Metrics: MAE, MSE, RMSE, R² Score

### Model Evaluation
- Train/test split: Divide data into training and testing subsets
- Cross-validation: Multiple train/test splits for robust evaluation
- Metrics: Measure model performance on unseen data

### Hyperparameter Tuning
- Find optimal model parameters
- GridSearchCV: Exhaustive search over specified parameters
- RandomizedSearchCV: Random sampling of parameters

### Feature Importance
- Understand which features contribute most to predictions
- Tree-based models provide feature importance scores
- Use to identify important variables

---

## Use Cases

### 1. Basic Classification

```python
from src import (
    load_iris_data,
    ClassificationModel,
    evaluate_classification_model
)

# Load data
X_train, X_test, y_train, y_test, _ = load_iris_data()

# Create and train model
model = ClassificationModel('random_forest')
model.train(X_train, y_train)

# Evaluate
results = evaluate_classification_model(
    model, X_train, X_test, y_train, y_test
)
```

### 2. Regression

```python
from src import (
    load_housing_data,
    RegressionModel,
    evaluate_regression_model
)

# Load data
X_train, X_test, y_train, y_test, _ = load_housing_data()

# Create and train model
model = RegressionModel('random_forest')
model.train(X_train, y_train)

# Evaluate
results = evaluate_regression_model(
    model, X_train, X_test, y_train, y_test
)
```

### 3. Model Comparison

```python
from src import ClassificationModel

X_train, X_test, y_train, y_test, _ = load_iris_data()

models = ['logistic_regression', 'decision_tree', 'random_forest', 'svm']
results = {}

for model_name in models:
    model = ClassificationModel(model_name)
    model.train(X_train, y_train)
    y_pred = model.predict(X_test)
    accuracy = (y_pred == y_test).mean()
    results[model_name] = accuracy

best_model = max(results, key=results.get)
print(f"Best model: {best_model} ({results[best_model]:.4f})")
```

### 4. Hyperparameter Tuning

```python
from src import ClassificationModel, tune_hyperparameters

X_train, X_test, y_train, y_test, _ = load_iris_data()

# Tune hyperparameters
best_params = tune_hyperparameters(
    X_train, y_train,
    model_name='random_forest',
    task='classification',
    cv=5
)

print(f"Best parameters: {best_params}")
```

---

## Tips for Learning

1. **Start with EDA**: Open `01_eda.ipynb` to understand data structure
2. **Try Classification**: Open `02_classification.ipynb` to see algorithms in action
3. **Try Regression**: Open `03_regression.ipynb` to learn regression
4. **Modify Examples**: Change code in notebooks to experiment
5. **Read Documentation**: Check docstrings in source files
6. **Compare Models**: Use model comparison to understand strengths/weaknesses
7. **Analyze Results**: Study confusion matrices and feature importance
8. **Run Tests**: Verify everything works with `python run_tests.py`

---

## Common Issues and Solutions

### Issue: ModuleNotFoundError
**Solution:** Make sure to install all requirements:
```bash
pip install -r requirements.txt
```

### Issue: Data not loading
**Solution:** The project uses sklearn built-in datasets (no external files needed)

### Issue: Jupyter notebooks not opening
**Solution:** Install jupyter and run:
```bash
pip install jupyter
jupyter notebook
```

### Issue: Tests not running
**Solution:** Make sure you're in the project root directory:
```bash
cd supervised-learning-project
python run_tests.py
```

---

## Resources

### In-Project
- `README.md` - Project overview and quick reference
- `notebooks/` - Interactive learning tutorials
- `src/` - Source code with docstrings

### Scikit-learn Documentation
- https://scikit-learn.org/stable/documentation.html
- https://scikit-learn.org/stable/modules/models.html

### Online Courses
- Andrew Ng's Machine Learning Course
- Fast.ai Practical Deep Learning
- Kaggle Learn

### Books
- "Introduction to Statistical Learning" (ISLR)
- "Machine Learning" by Tom Mitchell
- "Hands-On Machine Learning" by Aurélien Géron

---

## Next Steps

After learning the basics, try:

1. **Load Custom Data**: Use `load_custom_csv()` with your own datasets
2. **Explore Datasets**: Download from Kaggle and adapt the pipeline
3. **Feature Engineering**: Create and select meaningful features
4. **Advanced Models**: Explore ensemble methods and deep learning
5. **Deploy Models**: Save trained models and use for predictions
6. **Optimize Performance**: Use cross-validation and hyperparameter tuning

---

## Contributing

This is an educational project. Feel free to:
- Modify code and experiment
- Add new datasets
- Implement additional algorithms
- Create new notebooks
- Improve documentation

---

## Version History

- **v1.0** (Initial Release)
  - 4 classification models
  - 4 regression models
  - Comprehensive evaluation framework
  - 3 Jupyter notebooks
  - Complete test suite
  - Full documentation

---

## License

This project is provided for educational purposes.

---

## Support

For questions or issues:
1. Check the README.md for quick reference
2. Review docstrings in source code
3. Look at Jupyter notebooks for examples
4. Check test files for usage examples
5. Consult scikit-learn documentation

---

**Happy Learning!**
