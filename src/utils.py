"""Utility functions."""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, roc_curve, auc
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def plot_confusion_matrix(y_true, y_pred, labels=None, title='Confusion Matrix'):
    """Plot confusion matrix."""
    cm = confusion_matrix(y_true, y_pred)
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=labels, yticklabels=labels)
    plt.title(title)
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    
    return plt.gcf()


def plot_feature_importance(importances, feature_names, title='Feature Importance', top_n=10):
    """Plot feature importance."""
    # Get top N features
    indices = np.argsort(importances)[-top_n:]
    top_importances = importances[indices]
    top_names = [feature_names[i] for i in indices]
    
    plt.figure(figsize=(10, 6))
    plt.barh(range(len(top_importances)), top_importances)
    plt.yticks(range(len(top_importances)), top_names)
    plt.xlabel('Importance')
    plt.title(title)
    plt.tight_layout()
    
    return plt.gcf()


def plot_learning_curve(X_train, y_train, model, cv=5, scoring='accuracy'):
    """Plot learning curve."""
    from sklearn.model_selection import learning_curve
    
    train_sizes, train_scores, val_scores = learning_curve(
        model, X_train, y_train, cv=cv, scoring=scoring, n_jobs=-1
    )
    
    train_mean = np.mean(train_scores, axis=1)
    train_std = np.std(train_scores, axis=1)
    val_mean = np.mean(val_scores, axis=1)
    val_std = np.std(val_scores, axis=1)
    
    plt.figure(figsize=(10, 6))
    plt.plot(train_sizes, train_mean, 'o-', label='Training score', color='blue')
    plt.fill_between(train_sizes, train_mean - train_std, train_mean + train_std, alpha=0.1)
    plt.plot(train_sizes, val_mean, 'o-', label='Validation score', color='red')
    plt.fill_between(train_sizes, val_mean - val_std, val_mean + val_std, alpha=0.1)
    plt.xlabel('Training Set Size')
    plt.ylabel('Score')
    plt.title('Learning Curve')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    
    return plt.gcf()


def plot_residuals(y_true, y_pred, title='Residual Plot'):
    """Plot residuals for regression."""
    residuals = y_true - y_pred
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Residual plot
    axes[0].scatter(y_pred, residuals, alpha=0.6)
    axes[0].axhline(y=0, color='r', linestyle='--')
    axes[0].set_xlabel('Predicted Values')
    axes[0].set_ylabel('Residuals')
    axes[0].set_title('Residual Plot')
    axes[0].grid(True)
    
    # Histogram of residuals
    axes[1].hist(residuals, bins=20, edgecolor='black', alpha=0.7)
    axes[1].set_xlabel('Residuals')
    axes[1].set_ylabel('Frequency')
    axes[1].set_title('Distribution of Residuals')
    axes[1].grid(True)
    
    plt.tight_layout()
    return fig


def plot_actual_vs_predicted(y_true, y_pred, title='Actual vs Predicted'):
    """Plot actual vs predicted values."""
    plt.figure(figsize=(10, 6))
    plt.scatter(y_true, y_pred, alpha=0.6)
    
    # Add perfect prediction line
    min_val = min(y_true.min(), y_pred.min())
    max_val = max(y_true.max(), y_pred.max())
    plt.plot([min_val, max_val], [min_val, max_val], 'r--', lw=2, label='Perfect Prediction')
    
    plt.xlabel('Actual Values')
    plt.ylabel('Predicted Values')
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    
    return plt.gcf()


def compare_models_plot(results_dict, metric='accuracy'):
    """Plot comparison of multiple models."""
    models = list(results_dict.keys())
    scores = [results_dict[m][metric] for m in models]
    
    plt.figure(figsize=(10, 6))
    bars = plt.bar(models, scores, color='steelblue', edgecolor='black')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.4f}', ha='center', va='bottom')
    
    plt.ylabel(metric.capitalize())
    plt.title(f'Model Comparison - {metric.capitalize()}')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    
    return plt.gcf()


def print_model_summary(model, feature_names=None):
    """Print model summary."""
    logger.info("=" * 60)
    logger.info("MODEL SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Model Type: {type(model).__name__}")
    
    if hasattr(model, 'n_features_in_'):
        logger.info(f"Number of Features: {model.n_features_in_}")
    
    if feature_names and hasattr(model, 'feature_importances_'):
        importances = model.feature_importances_
        top_idx = np.argsort(importances)[-5:][::-1]
        logger.info("\nTop 5 Important Features:")
        for i, idx in enumerate(top_idx, 1):
            logger.info(f"  {i}. {feature_names[idx]}: {importances[idx]:.4f}")
    
    logger.info("=" * 60)
