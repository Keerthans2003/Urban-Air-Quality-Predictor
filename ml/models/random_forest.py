"""
Random Forest Regression model for AQI prediction
"""

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib
import logging
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RandomForestModel:
    """Random Forest Regression model for AQI prediction"""
    
    def __init__(self, n_estimators=100, max_depth=10, random_state=42, model_path=None):
        """
        Initialize the Random Forest model
        
        Args:
            n_estimators: Number of trees in the forest
            max_depth: Maximum depth of the trees
            random_state: Random seed for reproducibility
            model_path: Path to save/load the model
        """
        self.model = RandomForestRegressor(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=random_state,
            n_jobs=-1  # Use all available cores
        )
        self.model_path = model_path
        self.is_trained = False
        
    def train(self, X_train, y_train):
        """
        Train the Random Forest model
        
        Args:
            X_train: Training features
            y_train: Training target
        
        Returns:
            Training metrics
        """
        try:
            # Train the model
            self.model.fit(X_train, y_train)
            self.is_trained = True
            
            # Make predictions on training set
            y_pred = self.model.predict(X_train)
            
            # Calculate metrics
            metrics = {
                'rmse': np.sqrt(mean_squared_error(y_train, y_pred)),
                'mae': mean_absolute_error(y_train, y_pred),
                'r2': r2_score(y_train, y_pred)
            }
            
            logger.info(f"Random Forest model trained successfully")
            logger.info(f"Training RMSE: {metrics['rmse']:.4f}")
            logger.info(f"Training MAE: {metrics['mae']:.4f}")
            logger.info(f"Training R²: {metrics['r2']:.4f}")
            
            return metrics
            
        except Exception as e:
            logger.error(f"Error training Random Forest model: {e}")
            return None
    
    def evaluate(self, X_test, y_test):
        """
        Evaluate the model on test data
        
        Args:
            X_test: Test features
            y_test: Test target
        
        Returns:
            Evaluation metrics
        """
        try:
            if not self.is_trained:
                logger.error("Model is not trained yet")
                return None
            
            # Make predictions
            y_pred = self.model.predict(X_test)
            
            # Calculate metrics
            metrics = {
                'rmse': np.sqrt(mean_squared_error(y_test, y_pred)),
                'mae': mean_absolute_error(y_test, y_pred),
                'r2': r2_score(y_test, y_pred)
            }
            
            logger.info(f"Random Forest model evaluation")
            logger.info(f"Test RMSE: {metrics['rmse']:.4f}")
            logger.info(f"Test MAE: {metrics['mae']:.4f}")
            logger.info(f"Test R²: {metrics['r2']:.4f}")
            
            return metrics
            
        except Exception as e:
            logger.error(f"Error evaluating Random Forest model: {e}")
            return None
    
    def predict(self, X):
        """
        Make predictions using the trained model
        
        Args:
            X: Input features
        
        Returns:
            Predictions
        """
        try:
            if not self.is_trained:
                logger.error("Model is not trained yet")
                return None
            
            predictions = self.model.predict(X)
            return predictions
            
        except Exception as e:
            logger.error(f"Error making predictions: {e}")
            return None
    
    def save_model(self, filepath=None):
        """
        Save the trained model
        
        Args:
            filepath: Path to save the model
        """
        try:
            if not self.is_trained:
                logger.error("Model is not trained yet")
                return False
            
            save_path = filepath or self.model_path
            if not save_path:
                logger.error("No model path provided")
                return False
            
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            
            # Save the model
            joblib.dump(self.model, save_path)
            logger.info(f"Model saved to {save_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error saving model: {e}")
            return False
    
    def load_model(self, filepath=None):
        """
        Load a trained model
        
        Args:
            filepath: Path to load the model from
        """
        try:
            load_path = filepath or self.model_path
            if not load_path:
                logger.error("No model path provided")
                return False
            
            # Load the model
            self.model = joblib.load(load_path)
            self.is_trained = True
            logger.info(f"Model loaded from {load_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            return False
    
    def get_feature_importance(self, feature_names):
        """
        Get feature importance from the Random Forest model
        
        Args:
            feature_names: List of feature names
        
        Returns:
            Dictionary of feature importances
        """
        try:
            if not self.is_trained:
                logger.error("Model is not trained yet")
                return None
            
            importances = self.model.feature_importances_
            importance_dict = dict(zip(feature_names, importances))
            
            # Sort by importance
            sorted_importance = dict(
                sorted(importance_dict.items(), key=lambda x: x[1], reverse=True)
            )
            
            return sorted_importance
            
        except Exception as e:
            logger.error(f"Error getting feature importance: {e}")
            return None


if __name__ == "__main__":
    # Test the Random Forest model
    from data_preprocessing import DataPreprocessor
    
    # Load and preprocess data
    preprocessor = DataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess_pipeline()
    
    if X_train is not None:
        # Create and train model
        model = RandomForestModel(n_estimators=100, max_depth=10)
        model.model_path = 'ml/models/random_forest_model.pkl'
        
        train_metrics = model.train(X_train, y_train)
        test_metrics = model.evaluate(X_test, y_test)
        
        # Save model
        model.save_model()
        
        print("Random Forest model test successful!")
