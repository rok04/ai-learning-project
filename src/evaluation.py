"""Model evaluation and metrics."""

import numpy as np
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score,
    mean_absolute_error, mean_squared_error, r2_score
)
from sklearn.model_selection import cross_val_score, StratifiedKFold, KFold
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ClassificationEvaluator:
    """Evaluate classification models."""
    
    @staticmethod
    def evaluate(y_true, y_pred):
        """Calculate classification metrics."""
        metrics = {
            'accuracy': accuracy_score(y_true, y_pred),
            'precision': precision_score(y_true, y_pred, average='weighted', zero_division=0),
            'recall': recall_score(y_true, y_pred, average='weighted', zero_division=0),
            'f1': f1_score(y_true, y_pred, average='weighted', zero_division=0),
            'confusion_matrix': confusion_matrix(y_true, y_pred)
        }
        return metrics
    
    @staticmethod
    def print_report(y_true, y_pred, target_names=None):
        """Print detailed classification report."""
        report = classification_report(y_true, y_pred, target_names=target_names, zero_division=0)
        logger.info("\nClassification Report:\n" + report)
        return report
    
    @staticmethod
    def cross_validate(model, X, y, cv=5):
        """Perform k-fold cross-validation."""
        skf = StratifiedKFold(n_splits=cv, shuffle=True, random_state=42)
        scores = cross_val_score(model, X, y, cv=skf, scoring='accuracy')
        
        logger.info(f"Cross-validation scores: {scores}")
        logger.info(f"Mean CV score: {scores.mean():.4f} (+/- {scores.std():.4f})")
        
        return scores


class RegressionEvaluator:
    """Evaluate regression models."""
    
    @staticmethod
    def evaluate(y_true, y_pred):
        """Calculate regression metrics."""
        mae = mean_absolute_error(y_true, y_pred)
        mse = mean_squared_error(y_true, y_pred)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_true, y_pred)
        
        metrics = {
            'mae': mae,
            'mse': mse,
            'rmse': rmse,
            'r2': r2
        }
        
        logger.info(f"MAE: {mae:.4f}")
        logger.info(f"MSE: {mse:.4f}")
        logger.info(f"RMSE: {rmse:.4f}")
        logger.info(f"R² Score: {r2:.4f}")
        
        return metrics
    
    @staticmethod
    def cross_validate(model, X, y, cv=5):
        """Perform k-fold cross-validation."""
        kf = KFold(n_splits=cv, shuffle=True, random_state=42)
        scores = cross_val_score(model, X, y, cv=kf, scoring='r2')
        
        logger.info(f"Cross-validation R² scores: {scores}")
        logger.info(f"Mean CV score: {scores.mean():.4f} (+/- {scores.std():.4f})")
        
        return scores


class ModelComparator:
    """Compare multiple models."""
    
    def __init__(self, task='classification'):
        """Initialize model comparator."""
        self.task = task
        self.results = {}
    
    def compare_models(self, models_dict, X_test, y_test):
        """Compare multiple trained models."""
        logger.info(f"Comparing {len(models_dict)} models...")
        
        for model_name, model in models_dict.items():
            y_pred = model.predict(X_test)
            
            if self.task == 'classification':
                metrics = ClassificationEvaluator.evaluate(y_test, y_pred)
                score = metrics['accuracy']
            else:
                metrics = RegressionEvaluator.evaluate(y_test, y_pred)
                score = metrics['r2']
            
            self.results[model_name] = {
                'metrics': metrics,
                'score': score
            }
            
            logger.info(f"{model_name}: Score = {score:.4f}")
        
        return self.results
    
    def get_best_model(self):
        """Get best performing model."""
        if not self.results:
            logger.error("No results available. Run compare_models first.")
            return None
        
        best_model = max(self.results.items(), key=lambda x: x[1]['score'])
        logger.info(f"Best model: {best_model[0]} (Score: {best_model[1]['score']:.4f})")
        
        return best_model[0], best_model[1]


def evaluate_classification_model(model, X_train, X_test, y_train, y_test, cv=5):
    """Complete evaluation for classification model."""
    logger.info("=" * 60)
    logger.info("CLASSIFICATION MODEL EVALUATION")
    logger.info("=" * 60)
    
    # Training set evaluation
    y_train_pred = model.predict(X_train)
    train_metrics = ClassificationEvaluator.evaluate(y_train, y_train_pred)
    logger.info(f"\nTraining Accuracy: {train_metrics['accuracy']:.4f}")
    
    # Test set evaluation
    y_test_pred = model.predict(X_test)
    test_metrics = ClassificationEvaluator.evaluate(y_test, y_test_pred)
    logger.info(f"Test Accuracy: {test_metrics['accuracy']:.4f}")
    
    # Cross-validation
    logger.info("\nCross-Validation Results:")
    cv_scores = ClassificationEvaluator.cross_validate(model, X_train, y_train, cv=cv)
    
    return {
        'train': train_metrics,
        'test': test_metrics,
        'cv_scores': cv_scores
    }


def evaluate_regression_model(model, X_train, X_test, y_train, y_test, cv=5):
    """Complete evaluation for regression model."""
    logger.info("=" * 60)
    logger.info("REGRESSION MODEL EVALUATION")
    logger.info("=" * 60)
    
    # Training set evaluation
    y_train_pred = model.predict(X_train)
    logger.info("\nTraining Metrics:")
    train_metrics = RegressionEvaluator.evaluate(y_train, y_train_pred)
    
    # Test set evaluation
    y_test_pred = model.predict(X_test)
    logger.info("\nTest Metrics:")
    test_metrics = RegressionEvaluator.evaluate(y_test, y_test_pred)
    
    # Cross-validation
    logger.info("\nCross-Validation Results:")
    cv_scores = RegressionEvaluator.cross_validate(model, X_train, y_train, cv=cv)
    
    return {
        'train': train_metrics,
        'test': test_metrics,
        'cv_scores': cv_scores
    }
