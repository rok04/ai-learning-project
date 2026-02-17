"""
Configuration for supervised learning project
"""

# Data configuration
DATA_CONFIG = {
    'train_test_split': 0.2,
    'random_state': 42,
    'scale_features': True,
}

# Model configuration
MODEL_CONFIG = {
    'random_forest': {
        'n_estimators': 100,
        'max_depth': 10,
        'min_samples_split': 5,
        'random_state': 42,
    },
    'decision_tree': {
        'max_depth': 5,
        'min_samples_split': 5,
        'random_state': 42,
    },
    'logistic_regression': {
        'max_iter': 1000,
        'random_state': 42,
    },
    'svm': {
        'kernel': 'rbf',
        'C': 1.0,
        'gamma': 'scale',
    },
    'linear_regression': {
        'fit_intercept': True,
    },
    'svr': {
        'kernel': 'rbf',
        'C': 1.0,
        'gamma': 'scale',
    },
}

# Cross-validation configuration
CV_CONFIG = {
    'n_splits': 5,
    'random_state': 42,
    'shuffle': True,
}

# Hyperparameter tuning configuration
TUNING_CONFIG = {
    'cv': 5,
    'scoring': 'accuracy',
    'random_forest': {
        'n_estimators': [50, 100, 200],
        'max_depth': [5, 10, 15, None],
        'min_samples_split': [2, 5, 10],
    }
}

# Evaluation configuration
EVAL_CONFIG = {
    'cv_folds': 5,
    'metrics': ['accuracy', 'precision', 'recall', 'f1'],
}

# Paths
PATHS = {
    'data_raw': 'data/raw/',
    'data_processed': 'data/processed/',
    'models': 'models/',
    'results': 'results/',
    'logs': 'logs/',
}
