"""Model definitions and training utilities."""

import numpy as np
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.svm import SVC, SVR
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import logging
import joblib
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ClassificationModel:
    """Classification model wrapper."""
    
    MODELS = {
        'logistic_regression': LogisticRegression(max_iter=1000, random_state=42),
        'decision_tree': DecisionTreeClassifier(random_state=42),
        'random_forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'svm': SVC(kernel='rbf', random_state=42)
    }
    
    def __init__(self, model_name='random_forest'):
        """Initialize classification model."""
        if model_name not in self.MODELS:
            raise ValueError(f"Unknown model: {model_name}")
        
        self.model_name = model_name
        self.model = self.MODELS[model_name]
        logger.info(f"Initialized {model_name}")
    
    def train(self, X_train, y_train):
        """Train the model."""
        logger.info(f"Training {self.model_name}...")
        self.model.fit(X_train, y_train)
        logger.info(f"Training complete")
    
    def predict(self, X):
        """Make predictions."""
        return self.model.predict(X)
    
    def predict_proba(self, X):
        """Get prediction probabilities."""
        if hasattr(self.model, 'predict_proba'):
            return self.model.predict_proba(X)
        else:
            logger.warning(f"{self.model_name} does not support predict_proba")
            return None
    
    def feature_importance(self):
        """Get feature importance if available."""
        if hasattr(self.model, 'feature_importances_'):
            return self.model.feature_importances_
        elif hasattr(self.model, 'coef_'):
            return np.abs(self.model.coef_[0])
        else:
            return None
    
    def save(self, filepath):
        """Save the model."""
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.model, filepath)
        logger.info(f"Model saved to {filepath}")
    
    def load(self, filepath):
        """Load the model."""
        self.model = joblib.load(filepath)
        logger.info(f"Model loaded from {filepath}")


class RegressionModel:
    """Regression model wrapper."""
    
    MODELS = {
        'linear_regression': LinearRegression(),
        'decision_tree': DecisionTreeRegressor(random_state=42),
        'random_forest': RandomForestRegressor(n_estimators=100, random_state=42),
        'svr': SVR(kernel='rbf')
    }
    
    def __init__(self, model_name='random_forest'):
        """Initialize regression model."""
        if model_name not in self.MODELS:
            raise ValueError(f"Unknown model: {model_name}")
        
        self.model_name = model_name
        self.model = self.MODELS[model_name]
        logger.info(f"Initialized {model_name}")
    
    def train(self, X_train, y_train):
        """Train the model."""
        logger.info(f"Training {self.model_name}...")
        self.model.fit(X_train, y_train)
        logger.info(f"Training complete")
    
    def predict(self, X):
        """Make predictions."""
        return self.model.predict(X)
    
    def feature_importance(self):
        """Get feature importance if available."""
        if hasattr(self.model, 'feature_importances_'):
            return self.model.feature_importances_
        elif hasattr(self.model, 'coef_'):
            return np.abs(self.model.coef_)
        else:
            return None
    
    def save(self, filepath):
        """Save the model."""
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.model, filepath)
        logger.info(f"Model saved to {filepath}")
    
    def load(self, filepath):
        """Load the model."""
        self.model = joblib.load(filepath)
        logger.info(f"Model loaded from {filepath}")


class ModelComparison:
    """Compare multiple models."""
    
    def __init__(self, task='classification'):
        """Initialize model comparison."""
        self.task = task
        if task == 'classification':
            self.available_models = list(ClassificationModel.MODELS.keys())
        else:
            self.available_models = list(RegressionModel.MODELS.keys())
    
    def train_all(self, X_train, y_train):
        """Train all available models."""
        results = {}
        
        logger.info(f"Training all {self.task} models...")
        
        for model_name in self.available_models:
            try:
                if self.task == 'classification':
                    model = ClassificationModel(model_name)
                else:
                    model = RegressionModel(model_name)
                
                model.train(X_train, y_train)
                results[model_name] = model
                logger.info(f"✓ {model_name} trained")
            except Exception as e:
                logger.error(f"✗ {model_name} failed: {e}")
        
        return results


def tune_hyperparameters(X_train, y_train, model_name, task='classification', cv=5):
    """Tune hyperparameters using GridSearchCV."""
    
    param_grids = {
        'classification': {
            'logistic_regression': {
                'C': [0.1, 1, 10],
                'solver': ['lbfgs', 'liblinear']
            },
            'decision_tree': {
                'max_depth': [3, 5, 7, 10],
                'min_samples_split': [2, 5, 10]
            },
            'random_forest': {
                'n_estimators': [50, 100, 200],
                'max_depth': [5, 10, 15]
            },
            'svm': {
                'C': [0.1, 1, 10],
                'kernel': ['linear', 'rbf']
            }
        },
        'regression': {
            'linear_regression': {},
            'decision_tree': {
                'max_depth': [3, 5, 7, 10],
                'min_samples_split': [2, 5, 10]
            },
            'random_forest': {
                'n_estimators': [50, 100, 200],
                'max_depth': [5, 10, 15]
            },
            'svr': {
                'C': [0.1, 1, 10],
                'kernel': ['linear', 'rbf']
            }
        }
    }
    
    if task == 'classification':
        model = ClassificationModel.MODELS[model_name]
    else:
        model = RegressionModel.MODELS[model_name]
    
    param_grid = param_grids[task].get(model_name, {})
    
    if not param_grid:
        logger.info(f"No hyperparameters to tune for {model_name}")
        return {}
    
    logger.info(f"Tuning {model_name} hyperparameters...")
    
    grid_search = GridSearchCV(model, param_grid, cv=cv, n_jobs=-1)
    grid_search.fit(X_train, y_train)
    
    logger.info(f"Best parameters: {grid_search.best_params_}")
    logger.info(f"Best CV score: {grid_search.best_score_:.4f}")
    
    return grid_search.best_params_, grid_search.best_score_
