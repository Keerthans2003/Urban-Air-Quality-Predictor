"""
Model training script
Trains multiple ML models and selects the best performing one
"""

import os
import sys
import logging
import json
from datetime import datetime

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ml.data_preprocessing import DataPreprocessor
from ml.feature_engineering import FeatureEngineer
from ml.models.linear_regression import LinearRegressionModel
from ml.models.random_forest import RandomForestModel
from ml.models.lstm import LSTMModel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ModelTrainer:
    """Class for training and comparing ML models"""
    
    def __init__(self, model_path='ml/models'):
        """
        Initialize the model trainer
        
        Args:
            model_path: Path to save models
        """
        self.model_path = model_path
        self.models = {}
        self.results = {}
        self.best_model = None
        self.best_model_name = None
        
        # Create model directory if it doesn't exist
        os.makedirs(model_path, exist_ok=True)
        
    def prepare_data(self):
        """
        Prepare data for training
        
        Returns:
            X_train, X_test, y_train, y_test
        """
        try:
            logger.info("Preparing data for training...")
            
            # Load and preprocess data
            preprocessor = DataPreprocessor()
            df = preprocessor.load_data()
            
            if df is None:
                logger.error("Failed to load data")
                return None, None, None, None
            
            # Clean data
            df = preprocessor.clean_data(df)
            
            # Convert date column
            df = preprocessor.convert_date_column(df)
            
            # Encode categorical columns
            df = preprocessor.encode_categorical_columns(df)
            
            # Apply feature engineering
            engineer = FeatureEngineer()
            df = engineer.feature_engineering_pipeline(df)
            
            # Prepare features
            X, y = preprocessor.prepare_features(df)
            
            if X is None or y is None:
                logger.error("Failed to prepare features")
                return None, None, None, None
            
            # Scale features
            X_scaled = preprocessor.scale_features(X, fit=True)
            
            # Split data
            X_train, X_test, y_train, y_test = preprocessor.split_data(X_scaled, y)
            
            # Save preprocessor for later use
            preprocessor.save_preprocessor(f'{self.model_path}/preprocessor.pkl')
            
            logger.info("Data preparation completed successfully")
            
            return X_train, X_test, y_train, y_test
            
        except Exception as e:
            logger.error(f"Error preparing data: {e}")
            return None, None, None, None
    
    def train_linear_regression(self, X_train, y_train, X_test, y_test):
        """
        Train Linear Regression model
        
        Args:
            X_train: Training features
            y_train: Training target
            X_test: Test features
            y_test: Test target
        
        Returns:
            Training and test metrics
        """
        try:
            logger.info("Training Linear Regression model...")
            
            model = LinearRegressionModel(model_path=f'{self.model_path}/linear_regression_model.pkl')
            
            # Train model
            train_metrics = model.train(X_train, y_train)
            
            # Evaluate model
            test_metrics = model.evaluate(X_test, y_test)
            
            # Save model
            model.save_model()
            
            self.models['linear_regression'] = model
            self.results['linear_regression'] = {
                'train_metrics': train_metrics,
                'test_metrics': test_metrics
            }
            
            logger.info("Linear Regression model trained and evaluated")
            
            return train_metrics, test_metrics
            
        except Exception as e:
            logger.error(f"Error training Linear Regression: {e}")
            return None, None
    
    def train_random_forest(self, X_train, y_train, X_test, y_test):
        """
        Train Random Forest model
        
        Args:
            X_train: Training features
            y_train: Training target
            X_test: Test features
            y_test: Test target
        
        Returns:
            Training and test metrics
        """
        try:
            logger.info("Training Random Forest model...")
            
            model = RandomForestModel(
                n_estimators=100,
                max_depth=10,
                model_path=f'{self.model_path}/random_forest_model.pkl'
            )
            
            # Train model
            train_metrics = model.train(X_train, y_train)
            
            # Evaluate model
            test_metrics = model.evaluate(X_test, y_test)
            
            # Save model
            model.save_model()
            
            self.models['random_forest'] = model
            self.results['random_forest'] = {
                'train_metrics': train_metrics,
                'test_metrics': test_metrics
            }
            
            logger.info("Random Forest model trained and evaluated")
            
            return train_metrics, test_metrics
            
        except Exception as e:
            logger.error(f"Error training Random Forest: {e}")
            return None, None
    
    def train_lstm(self, X_train, y_train, X_test, y_test):
        """
        Train LSTM model
        
        Args:
            X_train: Training features
            y_train: Training target
            X_test: Test features
            y_test: Test target
        
        Returns:
            Training and test metrics
        """
        try:
            logger.info("Training LSTM model...")
            
            # Split training data into train/validation for LSTM
            split_idx = int(len(X_train) * 0.8)
            X_train_lstm = X_train[:split_idx]
            y_train_lstm = y_train[:split_idx]
            X_val = X_train[split_idx:]
            y_val = y_train[split_idx:]
            
            model = LSTMModel(
                sequence_length=7,
                n_features=X_train.shape[1],
                units=50,
                dropout_rate=0.2,
                model_path=f'{self.model_path}/lstm_model.h5'
            )
            
            # Train model
            history = model.train(X_train_lstm, y_train_lstm, X_val, y_val, epochs=50, batch_size=32)
            
            # Evaluate model
            test_metrics = model.evaluate(X_test, y_test)
            
            # Save model
            model.save_model()
            
            self.models['lstm'] = model
            self.results['lstm'] = {
                'test_metrics': test_metrics,
                'history': history.history if history else None
            }
            
            logger.info("LSTM model trained and evaluated")
            
            return None, test_metrics
            
        except Exception as e:
            logger.error(f"Error training LSTM: {e}")
            return None, None
    
    def compare_models(self):
        """
        Compare model performance and select the best model
        
        Returns:
            Best model name and comparison results
        """
        try:
            logger.info("Comparing model performance...")
            
            comparison = {}
            
            for model_name, results in self.results.items():
                if 'test_metrics' in results and results['test_metrics']:
                    metrics = results['test_metrics']
                    comparison[model_name] = {
                        'rmse': metrics['rmse'],
                        'mae': metrics['mae'],
                        'r2': metrics['r2']
                    }
            
            # Select best model based on RMSE (lower is better)
            if comparison:
                best_model_name = min(comparison.items(), key=lambda x: x[1]['rmse'])[0]
                self.best_model_name = best_model_name
                self.best_model = self.models[best_model_name]
                
                logger.info(f"Best model: {best_model_name}")
                logger.info(f"Best model metrics: {comparison[best_model_name]}")
                
                return best_model_name, comparison
            
            return None, comparison
            
        except Exception as e:
            logger.error(f"Error comparing models: {e}")
            return None, {}
    
    def save_results(self):
        """Save training results to JSON file"""
        try:
            results_path = f'{self.model_path}/training_results.json'
            
            # Prepare results for JSON serialization
            serializable_results = {}
            for model_name, results in self.results.items():
                serializable_results[model_name] = {}
                for key, value in results.items():
                    if isinstance(value, dict):
                        serializable_results[model_name][key] = {
                            k: float(v) if isinstance(v, (int, float)) else v 
                            for k, v in value.items()
                        }
            
            # Add comparison
            _, comparison = self.compare_models()
            serializable_results['comparison'] = comparison
            serializable_results['best_model'] = self.best_model_name
            serializable_results['training_date'] = datetime.now().isoformat()
            
            # Save to JSON
            with open(results_path, 'w') as f:
                json.dump(serializable_results, f, indent=2)
            
            logger.info(f"Results saved to {results_path}")
            
        except Exception as e:
            logger.error(f"Error saving results: {e}")
    
    def train_all_models(self):
        """
        Train all models and select the best one
        
        Returns:
            Best model and results
        """
        try:
            logger.info("Starting model training pipeline...")
            
            # Prepare data
            X_train, X_test, y_train, y_test = self.prepare_data()
            
            if X_train is None:
                logger.error("Failed to prepare data")
                return None, None
            
            # Train Linear Regression
            self.train_linear_regression(X_train, y_train, X_test, y_test)
            
            # Train Random Forest
            self.train_random_forest(X_train, y_train, X_test, y_test)
            
            # Train LSTM (optional - can be skipped if TensorFlow is not available)
            try:
                self.train_lstm(X_train, y_train, X_test, y_test)
            except Exception as e:
                logger.warning(f"LSTM training skipped due to error: {e}")
            
            # Compare models
            best_model_name, comparison = self.compare_models()
            
            # Save results
            self.save_results()
            
            logger.info("Model training pipeline completed")
            
            return self.best_model, self.results
            
        except Exception as e:
            logger.error(f"Error in training pipeline: {e}")
            return None, None


def main():
    """Main function to run the training pipeline"""
    trainer = ModelTrainer()
    
    # Train all models
    best_model, results = trainer.train_all_models()
    
    if best_model:
        print("\n" + "="*50)
        print("MODEL TRAINING COMPLETED SUCCESSFULLY")
        print("="*50)
        print(f"\nBest Model: {trainer.best_model_name}")
        print("\nModel Comparison:")
        
        for model_name, metrics in trainer.results.items():
            if 'test_metrics' in metrics and metrics['test_metrics']:
                print(f"\n{model_name.upper()}:")
                print(f"  RMSE: {metrics['test_metrics']['rmse']:.4f}")
                print(f"  MAE: {metrics['test_metrics']['mae']:.4f}")
                print(f"  R²: {metrics['test_metrics']['r2']:.4f}")
        
        print("\n" + "="*50)
    else:
        print("Model training failed. Check logs for details.")


if __name__ == "__main__":
    main()
