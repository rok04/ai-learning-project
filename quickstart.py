"""
Quick start examples for the supervised learning project
"""

import sys
sys.path.insert(0, '.')

import numpy as np
from src import (
    load_iris_data,
    load_housing_data,
    ClassificationModel,
    RegressionModel,
    ClassificationEvaluator,
    RegressionEvaluator,
    plot_confusion_matrix,
    plot_feature_importance,
)


def quick_classification_example():
    """Quick example: Classification with Iris dataset"""
    print("\n" + "="*70)
    print("QUICK START: Classification Example")
    print("="*70)
    
    # Load data
    print("\n1. Loading Iris dataset...")
    X_train, X_test, y_train, y_test, features = load_iris_data()
    print(f"   Training set: {X_train.shape[0]} samples")
    print(f"   Test set: {X_test.shape[0]} samples")
    print(f"   Features: {X_train.shape[1]}")
    
    # Train model
    print("\n2. Training Random Forest model...")
    model = ClassificationModel('random_forest')
    model.train(X_train, y_train)
    
    # Predict
    print("\n3. Making predictions...")
    y_pred = model.predict(X_test)
    
    # Evaluate
    print("\n4. Evaluating model...")
    accuracy = np.mean(y_pred == y_test)
    print(f"   Accuracy: {accuracy:.4f}")
    
    # Feature importance
    importance = model.feature_importance()
    print("\n5. Top features:")
    sorted_idx = np.argsort(importance)[::-1]
    for i, idx in enumerate(sorted_idx[:3], 1):
        print(f"   {i}. {features[idx]}: {importance[idx]:.4f}")
    
    print("\n✓ Classification example completed successfully!")


def quick_regression_example():
    """Quick example: Regression with Housing dataset"""
    print("\n" + "="*70)
    print("QUICK START: Regression Example")
    print("="*70)
    
    # Load data
    print("\n1. Loading Housing dataset...")
    X_train, X_test, y_train, y_test, features = load_housing_data()
    print(f"   Training set: {X_train.shape[0]} samples")
    print(f"   Test set: {X_test.shape[0]} samples")
    print(f"   Features: {X_train.shape[1]}")
    
    # Train model
    print("\n2. Training Random Forest Regressor...")
    model = RegressionModel('random_forest')
    model.train(X_train, y_train)
    
    # Predict
    print("\n3. Making predictions...")
    y_pred = model.predict(X_test)
    
    # Evaluate
    print("\n4. Evaluating model...")
    mae = np.mean(np.abs(y_test - y_pred))
    rmse = np.sqrt(np.mean((y_test - y_pred) ** 2))
    r2 = 1 - np.sum((y_test - y_pred) ** 2) / np.sum((y_test - y_test.mean()) ** 2)
    
    print(f"   MAE: {mae:.4f}")
    print(f"   RMSE: {rmse:.4f}")
    print(f"   R² Score: {r2:.4f}")
    
    # Feature importance
    importance = model.feature_importance()
    print("\n5. Top features:")
    sorted_idx = np.argsort(importance)[::-1]
    for i, idx in enumerate(sorted_idx[:3], 1):
        print(f"   {i}. Feature {idx}: {importance[idx]:.4f}")
    
    print("\n✓ Regression example completed successfully!")


def quick_model_comparison():
    """Quick example: Compare different models"""
    print("\n" + "="*70)
    print("QUICK START: Model Comparison")
    print("="*70)
    
    # Load data
    print("\n1. Loading Iris dataset...")
    X_train, X_test, y_train, y_test, _ = load_iris_data()
    
    # Train multiple models
    print("\n2. Training models...")
    models = {
        'Logistic Regression': ClassificationModel('logistic_regression'),
        'Decision Tree': ClassificationModel('decision_tree'),
        'Random Forest': ClassificationModel('random_forest'),
        'SVM': ClassificationModel('svm'),
    }
    
    results = {}
    for name, model in models.items():
        model.train(X_train, y_train)
        y_pred = model.predict(X_test)
        accuracy = np.mean(y_pred == y_test)
        results[name] = accuracy
        print(f"   {name}: {accuracy:.4f}")
    
    # Find best model
    best_model = max(results, key=results.get)
    print(f"\n3. Best model: {best_model} (Accuracy: {results[best_model]:.4f})")
    
    print("\n✓ Model comparison completed successfully!")


if __name__ == '__main__':
    print("\nSupervised Learning Project - Quick Start Examples")
    print("=" * 70)
    
    try:
        # Run examples
        quick_classification_example()
        quick_regression_example()
        quick_model_comparison()
        
        print("\n" + "="*70)
        print("All quick start examples completed successfully!")
        print("="*70)
        print("\nNext steps:")
        print("  1. Run 'python main.py' for more detailed examples")
        print("  2. Open 'notebooks/01_eda.ipynb' for exploratory analysis")
        print("  3. Open 'notebooks/02_classification.ipynb' for classification tutorial")
        print("  4. Open 'notebooks/03_regression.ipynb' for regression tutorial")
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error running examples: {e}")
        import traceback
        traceback.print_exc()
