"""
LSTM (Long Short-Term Memory) model for AQI prediction
"""

import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout, Bidirectional
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import logging
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LSTMModel:
    """LSTM model for AQI prediction"""
    
    def __init__(self, sequence_length=7, n_features=1, units=50, dropout_rate=0.2, model_path=None):
        """
        Initialize the LSTM model
        
        Args:
            sequence_length: Length of input sequences
            n_features: Number of features
            units: Number of LSTM units
            dropout_rate: Dropout rate for regularization
            model_path: Path to save/load the model
        """
        self.sequence_length = sequence_length
        self.n_features = n_features
        self.units = units
        self.dropout_rate = dropout_rate
        self.model_path = model_path
        self.model = None
        self.is_trained = False
        
    def build_model(self):
        """
        Build the LSTM model architecture
        
        Returns:
            Compiled Keras model
        """
        try:
            model = Sequential()
            
            # First LSTM layer
            model.add(Bidirectional(
                LSTM(self.units, return_sequences=True, input_shape=(self.sequence_length, self.n_features))
            ))
            model.add(Dropout(self.dropout_rate))
            
            # Second LSTM layer
            model.add(Bidirectional(LSTM(self.units, return_sequences=False)))
            model.add(Dropout(self.dropout_rate))
            
            # Dense layers
            model.add(Dense(32, activation='relu'))
            model.add(Dropout(self.dropout_rate))
            model.add(Dense(16, activation='relu'))
            model.add(Dense(1, activation='linear'))
            
            # Compile the model
            model.compile(
                optimizer='adam',
                loss='mse',
                metrics=['mae']
            )
            
            self.model = model
            logger.info("LSTM model built successfully")
            logger.info(f"Model architecture:\n{model.summary()}")
            
            return model
            
        except Exception as e:
            logger.error(f"Error building LSTM model: {e}")
            return None
    
    def prepare_sequences(self, X, y):
        """
        Prepare sequences for LSTM training
        
        Args:
            X: Feature matrix
            y: Target vector
        
        Returns:
            X_seq, y_seq: Sequences for LSTM
        """
        try:
            X_seq = []
            y_seq = []
            
            for i in range(len(X) - self.sequence_length):
                X_seq.append(X[i:i + self.sequence_length])
                y_seq.append(y[i + self.sequence_length])
            
            X_seq = np.array(X_seq)
            y_seq = np.array(y_seq)
            
            logger.info(f"Sequences prepared: {len(X_seq)} sequences")
            logger.info(f"X_seq shape: {X_seq.shape}")
            logger.info(f"y_seq shape: {y_seq.shape}")
            
            return X_seq, y_seq
            
        except Exception as e:
            logger.error(f"Error preparing sequences: {e}")
            return None, None
    
    def train(self, X_train, y_train, X_val=None, y_val=None, epochs=100, batch_size=32):
        """
        Train the LSTM model
        
        Args:
            X_train: Training features
            y_train: Training target
            X_val: Validation features (optional)
            y_val: Validation target (optional)
            epochs: Number of training epochs
            batch_size: Batch size for training
        
        Returns:
            Training history
        """
        try:
            # Build model if not already built
            if self.model is None:
                self.build_model()
            
            # Prepare sequences
            X_train_seq, y_train_seq = self.prepare_sequences(X_train, y_train)
            
            if X_train_seq is None:
                return None
            
            # Prepare validation sequences if provided
            validation_data = None
            if X_val is not None and y_val is not None:
                X_val_seq, y_val_seq = self.prepare_sequences(X_val, y_val)
                validation_data = (X_val_seq, y_val_seq)
            
            # Setup callbacks
            callbacks = []
            
            # Early stopping
            early_stopping = EarlyStopping(
                monitor='val_loss' if validation_data else 'loss',
                patience=10,
                restore_best_weights=True
            )
            callbacks.append(early_stopping)
            
            # Model checkpoint
            if self.model_path:
                os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
                checkpoint = ModelCheckpoint(
                    self.model_path,
                    monitor='val_loss' if validation_data else 'loss',
                    save_best_only=True,
                    mode='min'
                )
                callbacks.append(checkpoint)
            
            # Train the model
            history = self.model.fit(
                X_train_seq, y_train_seq,
                validation_data=validation_data,
                epochs=epochs,
                batch_size=batch_size,
                callbacks=callbacks,
                verbose=1
            )
            
            self.is_trained = True
            logger.info("LSTM model trained successfully")
            
            return history
            
        except Exception as e:
            logger.error(f"Error training LSTM model: {e}")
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
            
            # Prepare sequences
            X_test_seq, y_test_seq = self.prepare_sequences(X_test, y_test)
            
            if X_test_seq is None:
                return None
            
            # Make predictions
            y_pred = self.model.predict(X_test_seq)
            
            # Calculate metrics
            metrics = {
                'rmse': np.sqrt(mean_squared_error(y_test_seq, y_pred)),
                'mae': mean_absolute_error(y_test_seq, y_pred),
                'r2': r2_score(y_test_seq, y_pred)
            }
            
            logger.info(f"LSTM model evaluation")
            logger.info(f"Test RMSE: {metrics['rmse']:.4f}")
            logger.info(f"Test MAE: {metrics['mae']:.4f}")
            logger.info(f"Test R²: {metrics['r2']:.4f}")
            
            return metrics
            
        except Exception as e:
            logger.error(f"Error evaluating LSTM model: {e}")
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
            
            # Prepare sequences
            X_seq, _ = self.prepare_sequences(X, np.zeros(len(X)))
            
            if X_seq is None:
                return None
            
            predictions = self.model.predict(X_seq)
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
            self.model.save(save_path)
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
            self.model = tf.keras.models.load_model(load_path)
            self.is_trained = True
            logger.info(f"Model loaded from {load_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            return False


if __name__ == "__main__":
    # Test the LSTM model
    from data_preprocessing import DataPreprocessor
    
    # Load and preprocess data
    preprocessor = DataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess_pipeline()
    
    if X_train is not None:
        # Create and train model
        model = LSTMModel(sequence_length=7, n_features=X_train.shape[1])
        model.model_path = 'ml/models/lstm_model.h5'
        
        history = model.train(X_train, y_train, epochs=50, batch_size=32)
        test_metrics = model.evaluate(X_test, y_test)
        
        # Save model
        model.save_model()
        
        print("LSTM model test successful!")
