"""Data loading and preprocessing utilities."""

import pandas as pd
import numpy as np
from sklearn.datasets import load_iris, load_boston
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataLoader:
    """Load and preprocess datasets."""
    
    def __init__(self, test_size=0.2, random_state=42):
        """Initialize data loader."""
        self.test_size = test_size
        self.random_state = random_state
        self.scaler = StandardScaler()
    
    def load_iris(self):
        """Load iris dataset (classification)."""
        logger.info("Loading iris dataset...")
        iris = load_iris()
        X = iris.data
        y = iris.target
        feature_names = iris.feature_names
        target_names = iris.target_names
        
        return X, y, feature_names, target_names
    
    def load_housing(self):
        """Load housing dataset (regression)."""
        logger.info("Loading housing dataset...")
        # Load from sklearn's load_boston (or use alternative)
        try:
            boston = load_boston()
            X = boston.data
            y = boston.target
            feature_names = boston.feature_names
        except AttributeError:
            # Alternative: manual loading
            logger.warning("Using alternative housing data source")
            data_url = "http://lib.stat.cmu.edu/datasets/boston"
            raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)
            X = np.hstack([raw_df.values[::2, :], raw_df.values[1::2, :2]])
            y = raw_df.values[1::2, 2]
            feature_names = None
        
        return X, y, feature_names
    
    def load_custom_csv(self, filepath, target_column, test_size=None):
        """Load custom CSV dataset."""
        logger.info(f"Loading dataset from {filepath}")
        df = pd.read_csv(filepath)
        
        # Separate features and target
        X = df.drop(columns=[target_column]).values
        y = df[target_column].values
        feature_names = df.drop(columns=[target_column]).columns.tolist()
        
        return X, y, feature_names
    
    def split_data(self, X, y):
        """Split data into train and test sets."""
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, 
            test_size=self.test_size,
            random_state=self.random_state
        )
        
        logger.info(f"Training set size: {X_train.shape[0]}")
        logger.info(f"Test set size: {X_test.shape[0]}")
        
        return X_train, X_test, y_train, y_test
    
    def scale_features(self, X_train, X_test):
        """Standardize features."""
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        logger.info("Features scaled")
        return X_train_scaled, X_test_scaled
    
    def process_pipeline(self, X, y, scale=True):
        """Complete preprocessing pipeline."""
        X_train, X_test, y_train, y_test = self.split_data(X, y)
        
        if scale:
            X_train, X_test = self.scale_features(X_train, X_test)
        
        return X_train, X_test, y_train, y_test


# Convenience functions
def load_iris_data():
    """Load and split iris dataset."""
    loader = DataLoader()
    X, y, feature_names, target_names = loader.load_iris()
    X_train, X_test, y_train, y_test = loader.process_pipeline(X, y)
    return X_train, X_test, y_train, y_test, feature_names, target_names


def load_housing_data():
    """Load and split housing dataset."""
    loader = DataLoader()
    X, y, feature_names = loader.load_housing()
    X_train, X_test, y_train, y_test = loader.process_pipeline(X, y)
    return X_train, X_test, y_train, y_test, feature_names
