"""
Tests for the data_loader module
"""

import sys
sys.path.insert(0, '..')

import numpy as np
import pytest
from src.data_loader import (
    load_iris_data,
    load_housing_data,
    DataLoader
)


def test_load_iris_data():
    """Test loading Iris dataset"""
    X_train, X_test, y_train, y_test, features = load_iris_data()
    
    # Check shapes
    assert X_train.shape[1] == 4, "Iris should have 4 features"
    assert len(features) == 4, "Feature names should have 4 items"
    assert X_train.shape[0] + X_test.shape[0] == 120, "Total samples should be 120 (80-20 split)"
    
    # Check train-test split
    assert X_train.shape[0] > X_test.shape[0], "Training set should be larger"
    
    # Check data types
    assert X_train.dtype == np.float64, "Features should be float64"
    assert y_train.dtype in [np.int32, np.int64], "Labels should be integer"


def test_load_housing_data():
    """Test loading Housing dataset"""
    X_train, X_test, y_train, y_test, features = load_housing_data()
    
    # Check shapes
    assert X_train.shape[1] == 13, "Housing should have 13 features"
    assert len(features) == 13, "Feature names should have 13 items"
    
    # Check train-test split
    assert X_train.shape[0] + X_test.shape[0] > 400, "Total samples should be around 506"
    
    # Check data types
    assert X_train.dtype == np.float64, "Features should be float64"
    assert y_train.dtype == np.float64, "Targets should be float64"


def test_data_loader_iris():
    """Test DataLoader class with Iris dataset"""
    loader = DataLoader()
    X_train, X_test, y_train, y_test, features = loader.load_iris()
    
    assert X_train is not None
    assert X_test is not None
    assert len(X_train) > 0


def test_data_loader_custom_split():
    """Test DataLoader train-test split"""
    loader = DataLoader()
    X, y = loader._get_iris_data()
    X_train, X_test, y_train, y_test = loader.split_data(X, y, test_size=0.3)
    
    total = len(X_train) + len(X_test)
    test_ratio = len(X_test) / total
    
    # Should be approximately 30% test set (allow 2% margin)
    assert 0.28 < test_ratio < 0.32, f"Test ratio should be ~30%, got {test_ratio:.2%}"


def test_data_loader_scaling():
    """Test feature scaling"""
    loader = DataLoader()
    X_train, X_test, y_train, y_test, _ = loader.load_iris()
    
    # Check that already scaled
    train_mean = np.abs(X_train.mean(axis=0)).mean()
    train_std = X_train.std(axis=0).mean()
    
    # Scaled data should have near-zero mean and unit variance
    assert train_mean < 0.1, "Scaled data should have near-zero mean"
    assert 0.9 < train_std < 1.1, "Scaled data should have unit variance"


if __name__ == '__main__':
    # Run basic tests
    print("Testing data_loader module...")
    
    test_load_iris_data()
    print("✓ test_load_iris_data passed")
    
    test_load_housing_data()
    print("✓ test_load_housing_data passed")
    
    test_data_loader_iris()
    print("✓ test_data_loader_iris passed")
    
    test_data_loader_custom_split()
    print("✓ test_data_loader_custom_split passed")
    
    test_data_loader_scaling()
    print("✓ test_data_loader_scaling passed")
    
    print("\nAll tests passed!")
