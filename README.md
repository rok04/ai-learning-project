# Supervised Learning Project - Educational Purpose

A comprehensive supervised learning project demonstrating classification and regression using real datasets from Kaggle.

## 📚 Project Overview

This project teaches supervised learning through practical examples:
- **Classification**: Predict categories (e.g., disease diagnosis, iris types)
- **Regression**: Predict continuous values (e.g., house prices, medical metrics)

## 🎯 Learning Objectives

✅ Data preprocessing and exploration  
✅ Train-test splitting and cross-validation  
✅ Multiple ML algorithms (Linear/Logistic Regression, Decision Trees, Random Forest, SVM)  
✅ Hyperparameter tuning and model evaluation  
✅ Feature importance and model interpretation  
✅ Performance metrics (accuracy, precision, recall, MAE, RMSE)  

## 📁 Project Structure

```
supervised-learning-project/
├── data/
│   ├── raw/                    # Original datasets
│   │   ├── iris.csv
│   │   └── housing.csv
│   ├── processed/              # Cleaned data
│   └── README.md
├── notebooks/
│   ├── 01_eda.ipynb           # Data exploration
│   ├── 02_classification.ipynb # Classification models
│   └── 03_regression.ipynb     # Regression models
├── src/
│   ├── __init__.py
│   ├── data_loader.py         # Load & preprocess data
│   ├── models.py              # Model definitions
│   ├── evaluation.py          # Metrics & evaluation
│   └── utils.py               # Helper functions
├── results/
│   ├── models/                # Trained models
│   └── metrics/               # Performance results
├── main.py                    # Run all models
├── requirements.txt
└── README.md
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Classification Example
```bash
python src/models.py --task classification
```

### 3. Run Regression Example
```bash
python src/models.py --task regression
```

### 4. Explore with Jupyter
```bash
jupyter notebook notebooks/01_eda.ipynb
```

## 📊 Datasets Used

### Classification: Iris Dataset
- **Samples**: 150
- **Features**: 4 (sepal length, width, petal length, width)
- **Classes**: 3 (Setosa, Versicolor, Virginica)
- **Task**: Predict iris species

### Regression: Housing Dataset
- **Samples**: 506
- **Features**: 13 (crime rate, rooms, age, etc.)
- **Target**: House prices
- **Task**: Predict house price

## 🤖 Models Implemented

### Classification
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- Support Vector Machine (SVM)

### Regression
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Support Vector Regression (SVR)

## 📈 Key Concepts Covered

### Data Preprocessing
- Missing value handling
- Feature scaling (StandardScaler, MinMaxScaler)
- Categorical encoding
- Train-test split
- Cross-validation (K-Fold, Stratified K-Fold)

### Model Training
- Hyperparameter tuning (GridSearchCV, RandomizedSearchCV)
- Feature importance analysis
- Learning curves
- Confusion matrices

### Evaluation Metrics
**Classification:**
- Accuracy, Precision, Recall, F1-Score
- ROC-AUC, Confusion Matrix

**Regression:**
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

## 💻 Usage Examples

### Example 1: Basic Classification
```python
from src.models import ClassificationModel
from src.data_loader import load_iris

X, y = load_iris()
model = ClassificationModel('random_forest')
model.train(X, y)
predictions = model.predict(X[:5])
```

### Example 2: With Cross-Validation
```python
from src.evaluation import evaluate_with_cv

scores = evaluate_with_cv(X, y, 'logistic_regression', cv=5)
print(f"Cross-validation scores: {scores}")
```

### Example 3: Hyperparameter Tuning
```python
from src.models import tune_hyperparameters

best_params = tune_hyperparameters(X, y, 'random_forest')
print(f"Best parameters: {best_params}")
```

## 📚 Learning Notebooks

### 01_eda.ipynb - Exploratory Data Analysis
- Load datasets
- Statistical summaries
- Visualizations (histograms, scatter plots, correlations)
- Identify patterns and outliers

### 02_classification.ipynb - Classification Models
- Train multiple classifiers
- Compare performance
- Hyperparameter tuning
- Feature importance
- Learning curves

### 03_regression.ipynb - Regression Models
- Train regression models
- Residual analysis
- Prediction accuracy
- Model comparison

## 🔧 Running Models

### Train and Evaluate
```bash
python main.py --task classification --model random_forest
python main.py --task regression --model linear_regression
```

### Cross-Validation
```bash
python main.py --task classification --cv 5
```

### Hyperparameter Tuning
```bash
python main.py --task classification --tune-hyperparameters
```

## 📊 Results

Results are saved to `results/` folder:
- Trained models → `results/models/`
- Performance metrics → `results/metrics/`
- Visualizations → `results/plots/`

## 🎓 What You'll Learn

1. **Data Handling**: Loading, cleaning, and preprocessing real data
2. **Model Selection**: When to use which algorithm
3. **Training & Evaluation**: Proper train-test methodology
4. **Diagnostics**: Understanding model performance and failures
5. **Tuning**: Improving model accuracy through hyperparameters
6. **Interpretation**: Understanding model decisions

## 🧪 Testing

```bash
# Run tests
pytest tests/ -v

# Test specific module
pytest tests/test_models.py -v
```

## 🔗 Resources

- [Kaggle Datasets](https://www.kaggle.com/)
- [scikit-learn Documentation](https://scikit-learn.org/)
- [Scikit-learn Tutorial](https://scikit-learn.org/stable/tutorial/index.html)
- [Machine Learning by Andrew Ng](https://www.coursera.org/learn/machine-learning)

## 📝 Next Steps

1. ✅ Complete classification notebook
2. ✅ Complete regression notebook
3. ✅ Add more datasets from Kaggle
4. ✅ Implement cross-validation examples
5. ✅ Add hyperparameter tuning
6. ✅ Create visualization dashboard

## 💡 Ideas for Extension

- Add neural networks (TensorFlow/Keras)
- Implement ensemble methods
- Add more Kaggle datasets
- Create a model comparison dashboard
- Add time-series forecasting
- Implement feature engineering techniques

---

**Created**: February 17, 2026  
**Purpose**: Educational supervised learning  
**Level**: Beginner to Intermediate
