"""Initialize src package."""

from .data_loader import DataLoader, load_iris_data, load_housing_data
from .models import ClassificationModel, RegressionModel, ModelComparison, tune_hyperparameters
from .evaluation import (
    ClassificationEvaluator, RegressionEvaluator, ModelComparator,
    evaluate_classification_model, evaluate_regression_model
)
from .utils import (
    plot_confusion_matrix, plot_feature_importance, plot_learning_curve,
    plot_residuals, plot_actual_vs_predicted, compare_models_plot
)

__all__ = [
    'DataLoader',
    'load_iris_data',
    'load_housing_data',
    'ClassificationModel',
    'RegressionModel',
    'ModelComparison',
    'tune_hyperparameters',
    'ClassificationEvaluator',
    'RegressionEvaluator',
    'ModelComparator',
    'evaluate_classification_model',
    'evaluate_regression_model',
    'plot_confusion_matrix',
    'plot_feature_importance',
    'plot_learning_curve',
    'plot_residuals',
    'plot_actual_vs_predicted',
    'compare_models_plot',
]
