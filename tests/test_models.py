"""
Tests for the models module
"""

import sys
sys.path.insert(0, '..')

import numpy as np
import pytest
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from src.models import ClassificationModel, RegressionModel


def setup_data():
    """Setup test data"""
    iris = load_iris()
    X, y = iris.data, iris.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)
    return X_train, X_test, y_train, y_test


def test_classification_model_logistic_regression():
    """Test Logistic Regression classifier"""
    X_train, X_test, y_train, y_test = setup_data()
    
    model = ClassificationModel('logistic_regression')
    model.train(X_train, y_train)
    
    y_pred = model.predict(X_test)
    
    # Check predictions
    assert len(y_pred) == len(y_test)
    assert all(pred in [0, 1, 2] for pred in y_pred), "Predictions should be class labels"
    
    # Check accuracy (should be > 0.9 for iris)
    accuracy = np.mean(y_pred == y_test)
    assert accuracy > 0.8, f"Accuracy should be > 0.8, got {accuracy:.2f}"


def test_classification_model_decision_tree():
    """Test Decision Tree classifier"""
    X_train, X_test, y_train, y_test = setup_data()
    
    model = ClassificationModel('decision_tree')
    model.train(X_train, y_train)
    
    y_pred = model.predict(X_test)
    accuracy = np.mean(y_pred == y_test)
    
    assert accuracy > 0.7, f"Accuracy should be > 0.7, got {accuracy:.2f}"


def test_classification_model_random_forest():
    """Test Random Forest classifier"""
    X_train, X_test, y_train, y_test = setup_data()
    
    model = ClassificationModel('random_forest')
    model.train(X_train, y_train)
    
    y_pred = model.predict(X_test)
    accuracy = np.mean(y_pred == y_test)
    
    assert accuracy > 0.8, f"Accuracy should be > 0.8, got {accuracy:.2f}"


def test_classification_model_svm():
    """Test SVM classifier"""
    X_train, X_test, y_train, y_test = setup_data()
    
    model = ClassificationModel('svm')
    model.train(X_train, y_train)
    
    y_pred = model.predict(X_test)
    accuracy = np.mean(y_pred == y_test)
    
    assert accuracy > 0.8, f"Accuracy should be > 0.8, got {accuracy:.2f}"


def test_classification_predict_proba():
    """Test probability predictions"""
    X_train, X_test, y_train, y_test = setup_data()
    
    model = ClassificationModel('logistic_regression')
    model.train(X_train, y_train)
    
    proba = model.predict_proba(X_test)
    
    # Check shape
    assert proba.shape[0] == len(X_test)
    assert proba.shape[1] == 3  # 3 classes
    
    # Probabilities should sum to 1
    assert np.allclose(proba.sum(axis=1), 1.0)


def test_classification_feature_importance():
    """Test feature importance for tree-based models"""
    X_train, X_test, y_train, y_test = setup_data()
    
    model = ClassificationModel('random_forest')
    model.train(X_train, y_train)
    
    importance = model.feature_importance()
    
    assert importance is not None
    assert len(importance) == 4  # 4 features in iris
    assert np.allclose(importance.sum(), 1.0)  # Should sum to 1


def test_regression_model():
    """Test regression models"""
    from sklearn.datasets import load_diabetes
    
    data = load_diabetes()
    X, y = data.data, data.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)
    
    # Test Linear Regression
    model = RegressionModel('linear_regression')
    model.train(X_train, y_train)
    y_pred = model.predict(X_test)
    
    assert len(y_pred) == len(y_test)
    assert y_pred.dtype in [np.float32, np.float64]


def test_invalid_model_name():
    """Test that invalid model name raises error"""
    with pytest.raises((ValueError, KeyError)):
        ClassificationModel('invalid_model_name')


if __name__ == '__main__':
    print("Testing models module...")
    
    test_classification_model_logistic_regression()
    print("✓ test_classification_model_logistic_regression passed")
    
    test_classification_model_decision_tree()
    print("✓ test_classification_model_decision_tree passed")
    
    test_classification_model_random_forest()
    print("✓ test_classification_model_random_forest passed")
    
    test_classification_model_svm()
    print("✓ test_classification_model_svm passed")
    
    test_classification_predict_proba()
    print("✓ test_classification_predict_proba passed")
    
    test_classification_feature_importance()
    print("✓ test_classification_feature_importance passed")
    
    test_regression_model()
    print("✓ test_regression_model passed")
    
    print("\nAll tests passed!")
