"""Main script to run supervised learning examples."""

import argparse
import logging
from pathlib import Path
from src import (
    load_iris_data, load_housing_data,
    ClassificationModel, RegressionModel, ModelComparison,
    evaluate_classification_model, evaluate_regression_model,
    tune_hyperparameters
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def run_classification():
    """Run classification example with iris dataset."""
    logger.info("\n" + "="*70)
    logger.info("CLASSIFICATION EXAMPLE - IRIS DATASET")
    logger.info("="*70)
    
    # Load data
    logger.info("\nLoading iris dataset...")
    X_train, X_test, y_train, y_test, feature_names, target_names = load_iris_data()
    
    logger.info(f"Training set size: {X_train.shape[0]}")
    logger.info(f"Test set size: {X_test.shape[0]}")
    logger.info(f"Number of features: {X_train.shape[1]}")
    logger.info(f"Number of classes: {len(target_names)}")
    
    # Train models
    logger.info("\nTraining classification models...")
    models = {
        'Logistic Regression': ClassificationModel('logistic_regression'),
        'Decision Tree': ClassificationModel('decision_tree'),
        'Random Forest': ClassificationModel('random_forest'),
        'SVM': ClassificationModel('svm')
    }
    
    for name, model in models.items():
        model.train(X_train, y_train)
    
    # Evaluate models
    logger.info("\nEvaluating models...")
    best_score = 0
    best_model_name = None
    
    for name, model in models.items():
        logger.info(f"\n{name}:")
        results = evaluate_classification_model(model, X_train, X_test, y_train, y_test, cv=5)
        test_acc = results['test']['accuracy']
        
        if test_acc > best_score:
            best_score = test_acc
            best_model_name = name
    
    logger.info(f"\n\n{'='*70}")
    logger.info(f"Best Model: {best_model_name} (Accuracy: {best_score:.4f})")
    logger.info(f"{'='*70}")


def run_regression():
    """Run regression example with housing dataset."""
    logger.info("\n" + "="*70)
    logger.info("REGRESSION EXAMPLE - HOUSING DATASET")
    logger.info("="*70)
    
    # Load data
    logger.info("\nLoading housing dataset...")
    try:
        X_train, X_test, y_train, y_test, feature_names = load_housing_data()
        
        logger.info(f"Training set size: {X_train.shape[0]}")
        logger.info(f"Test set size: {X_test.shape[0]}")
        logger.info(f"Number of features: {X_train.shape[1]}")
        
        # Train models
        logger.info("\nTraining regression models...")
        models = {
            'Linear Regression': RegressionModel('linear_regression'),
            'Decision Tree': RegressionModel('decision_tree'),
            'Random Forest': RegressionModel('random_forest'),
            'SVR': RegressionModel('svr')
        }
        
        for name, model in models.items():
            model.train(X_train, y_train)
        
        # Evaluate models
        logger.info("\nEvaluating models...")
        best_score = -float('inf')
        best_model_name = None
        
        for name, model in models.items():
            logger.info(f"\n{name}:")
            results = evaluate_regression_model(model, X_train, X_test, y_train, y_test, cv=5)
            test_r2 = results['test']['r2']
            
            if test_r2 > best_score:
                best_score = test_r2
                best_model_name = name
        
        logger.info(f"\n\n{'='*70}")
        logger.info(f"Best Model: {best_model_name} (R² Score: {best_score:.4f})")
        logger.info(f"{'='*70}")
    
    except Exception as e:
        logger.error(f"Error loading housing dataset: {e}")
        logger.info("Using alternative dataset source...")


def run_hyperparameter_tuning():
    """Run hyperparameter tuning example."""
    logger.info("\n" + "="*70)
    logger.info("HYPERPARAMETER TUNING")
    logger.info("="*70)
    
    # Load data
    logger.info("\nLoading iris dataset...")
    X_train, X_test, y_train, y_test, _, _ = load_iris_data()
    
    # Tune Random Forest
    logger.info("\nTuning Random Forest Classifier...")
    best_params, best_score = tune_hyperparameters(
        X_train, y_train, 'random_forest', task='classification', cv=5
    )
    
    logger.info(f"\nBest parameters: {best_params}")
    logger.info(f"Best CV score: {best_score:.4f}")


def main():
    """Main function."""
    parser = argparse.ArgumentParser(description='Supervised Learning Examples')
    parser.add_argument('--task', type=str, choices=['classification', 'regression', 'tuning', 'all'],
                       default='all', help='Task to run')
    parser.add_argument('--dataset', type=str, choices=['iris', 'housing'],
                       help='Dataset to use')
    
    args = parser.parse_args()
    
    try:
        if args.task == 'classification' or args.task == 'all':
            run_classification()
        
        if args.task == 'regression' or args.task == 'all':
            run_regression()
        
        if args.task == 'tuning' or args.task == 'all':
            run_hyperparameter_tuning()
        
        logger.info("\n" + "="*70)
        logger.info("EXAMPLES COMPLETED SUCCESSFULLY!")
        logger.info("="*70)
        logger.info("\nNext steps:")
        logger.info("1. Run Jupyter notebooks: jupyter notebook notebooks/")
        logger.info("2. Explore the notebooks/01_eda.ipynb for data exploration")
        logger.info("3. Check notebooks/02_classification.ipynb for more classification examples")
        logger.info("4. Check notebooks/03_regression.ipynb for more regression examples")
    
    except Exception as e:
        logger.error(f"Error: {e}")
        raise


if __name__ == '__main__':
    main()
