"""
Data preprocessing module for AQI prediction
Handles data loading, cleaning, and preparation for ML models
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import logging
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataPreprocessor:
    """Class for preprocessing AQI data"""
    
    def __init__(self, data_path=None):
        """
        Initialize the data preprocessor
        
        Args:
            data_path: Path to the data directory
        """
        self.data_path = data_path or os.path.join(os.path.dirname(__file__), '..', 'datasets')
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_columns = None
        self.target_column = 'aqi'
        
    def load_data(self, filename='aqi_data.csv'):
        """
        Load data from CSV file
        
        Args:
            filename: Name of the CSV file
        
        Returns:
            DataFrame with loaded data
        """
        try:
            file_path = os.path.join(self.data_path, filename)
            df = pd.read_csv(file_path)
            logger.info(f"Data loaded successfully from {file_path}")
            logger.info(f"Data shape: {df.shape}")
            return df
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            return None
    
    def clean_data(self, df):
        """
        Clean the data by handling missing values and outliers
        
        Args:
            df: Input DataFrame
        
        Returns:
            Cleaned DataFrame
        """
        try:
            # Make a copy to avoid modifying original
            df_clean = df.copy()
            
            # Check for missing values
            missing_values = df_clean.isnull().sum()
            logger.info(f"Missing values before cleaning:\n{missing_values}")
            
            # Handle missing values - fill with median for numeric columns
            numeric_columns = df_clean.select_dtypes(include=[np.number]).columns
            for col in numeric_columns:
                if df_clean[col].isnull().sum() > 0:
                    median_value = df_clean[col].median()
                    df_clean[col].fillna(median_value, inplace=True)
            
            # Handle missing values - fill with mode for categorical columns
            categorical_columns = df_clean.select_dtypes(include=['object']).columns
            for col in categorical_columns:
                if df_clean[col].isnull().sum() > 0:
                    mode_value = df_clean[col].mode()[0]
                    df_clean[col].fillna(mode_value, inplace=True)
            
            # Remove duplicates
            df_clean.drop_duplicates(inplace=True)
            
            # Handle outliers using IQR method for numeric columns
            for col in numeric_columns:
                if col != 'date':  # Skip date column
                    Q1 = df_clean[col].quantile(0.25)
                    Q3 = df_clean[col].quantile(0.75)
                    IQR = Q3 - Q1
                    lower_bound = Q1 - 1.5 * IQR
                    upper_bound = Q3 + 1.5 * IQR
                    
                    # Cap outliers instead of removing them
                    df_clean[col] = np.where(
                        df_clean[col] < lower_bound, lower_bound,
                        np.where(df_clean[col] > upper_bound, upper_bound, df_clean[col])
                    )
            
            logger.info(f"Data shape after cleaning: {df_clean.shape}")
            logger.info(f"Missing values after cleaning:\n{df_clean.isnull().sum()}")
            
            return df_clean
            
        except Exception as e:
            logger.error(f"Error cleaning data: {e}")
            return None
    
    def convert_date_column(self, df, date_column='date'):
        """
        Convert date column to datetime and extract features
        
        Args:
            df: Input DataFrame
            date_column: Name of the date column
        
        Returns:
            DataFrame with date features extracted
        """
        try:
            df = df.copy()
            
            # Convert to datetime
            df[date_column] = pd.to_datetime(df[date_column])
            
            # Extract date features
            df['year'] = df[date_column].dt.year
            df['month'] = df[date_column].dt.month
            df['day'] = df[date_column].dt.day
            df['day_of_week'] = df[date_column].dt.dayofweek
            df['day_of_year'] = df[date_column].dt.dayofyear
            
            logger.info("Date features extracted successfully")
            return df
            
        except Exception as e:
            logger.error(f"Error converting date column: {e}")
            return df
    
    def encode_categorical_columns(self, df):
        """
        Encode categorical columns using label encoding
        
        Args:
            df: Input DataFrame
        
        Returns:
            DataFrame with encoded categorical columns
        """
        try:
            df = df.copy()
            
            # Identify categorical columns
            categorical_columns = df.select_dtypes(include=['object']).columns
            
            # Encode each categorical column
            for col in categorical_columns:
                if col != 'date':  # Skip date column
                    df[col] = self.label_encoder.fit_transform(df[col].astype(str))
            
            logger.info(f"Categorical columns encoded: {list(categorical_columns)}")
            return df
            
        except Exception as e:
            logger.error(f"Error encoding categorical columns: {e}")
            return df
    
    def prepare_features(self, df):
        """
        Prepare features for ML models
        
        Args:
            df: Input DataFrame
        
        Returns:
            Feature matrix (X) and target vector (y)
        """
        try:
            df = df.copy()
            
            # Define feature columns (exclude target and date)
            exclude_columns = ['date', 'city', 'aqi']
            feature_columns = [col for col in df.columns if col not in exclude_columns]
            
            self.feature_columns = feature_columns
            
            # Prepare features and target
            X = df[feature_columns]
            y = df[self.target_column]
            
            logger.info(f"Features prepared: {len(feature_columns)} features")
            logger.info(f"Feature columns: {feature_columns}")
            
            return X, y
            
        except Exception as e:
            logger.error(f"Error preparing features: {e}")
            return None, None
    
    def scale_features(self, X, fit=True):
        """
        Scale features using StandardScaler
        
        Args:
            X: Feature matrix
            fit: Whether to fit the scaler (True for training, False for testing)
        
        Returns:
            Scaled feature matrix
        """
        try:
            if fit:
                X_scaled = self.scaler.fit_transform(X)
                logger.info("Features scaled (fit)")
            else:
                X_scaled = self.scaler.transform(X)
                logger.info("Features scaled (transform)")
            
            return X_scaled
            
        except Exception as e:
            logger.error(f"Error scaling features: {e}")
            return X
    
    def split_data(self, X, y, test_size=0.2, random_state=42):
        """
        Split data into training and testing sets
        
        Args:
            X: Feature matrix
            y: Target vector
            test_size: Proportion of data for testing
            random_state: Random seed for reproducibility
        
        Returns:
            X_train, X_test, y_train, y_test
        """
        try:
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=test_size, random_state=random_state
            )
            
            logger.info(f"Data split: Train={len(X_train)}, Test={len(X_test)}")
            
            return X_train, X_test, y_train, y_test
            
        except Exception as e:
            logger.error(f"Error splitting data: {e}")
            return None, None, None, None
    
    def preprocess_pipeline(self, filename='aqi_data.csv', test_size=0.2, random_state=42):
        """
        Complete preprocessing pipeline
        
        Args:
            filename: Name of the CSV file
            test_size: Proportion of data for testing
            random_state: Random seed for reproducibility
        
        Returns:
            X_train, X_test, y_train, y_test
        """
        try:
            # Load data
            df = self.load_data(filename)
            if df is None:
                return None, None, None, None
            
            # Clean data
            df = self.clean_data(df)
            if df is None:
                return None, None, None, None
            
            # Convert date column
            df = self.convert_date_column(df)
            
            # Encode categorical columns
            df = self.encode_categorical_columns(df)
            
            # Prepare features
            X, y = self.prepare_features(df)
            if X is None or y is None:
                return None, None, None, None
            
            # Scale features
            X_scaled = self.scale_features(X, fit=True)
            
            # Split data
            X_train, X_test, y_train, y_test = self.split_data(
                X_scaled, y, test_size=test_size, random_state=random_state
            )
            
            logger.info("Preprocessing pipeline completed successfully")
            
            return X_train, X_test, y_train, y_test
            
        except Exception as e:
            logger.error(f"Error in preprocessing pipeline: {e}")
            return None, None, None, None
    
    def save_preprocessor(self, filepath):
        """
        Save the preprocessor object
        
        Args:
            filepath: Path to save the preprocessor
        """
        try:
            import joblib
            joblib.dump(self, filepath)
            logger.info(f"Preprocessor saved to {filepath}")
        except Exception as e:
            logger.error(f"Error saving preprocessor: {e}")
    
    def load_preprocessor(self, filepath):
        """
        Load a preprocessor object
        
        Args:
            filepath: Path to load the preprocessor from
        
        Returns:
            Loaded preprocessor object
        """
        try:
            import joblib
            self = joblib.load(filepath)
            logger.info(f"Preprocessor loaded from {filepath}")
            return self
        except Exception as e:
            logger.error(f"Error loading preprocessor: {e}")
            return None


if __name__ == "__main__":
    # Test the preprocessor
    preprocessor = DataPreprocessor()
    X_train, X_test, y_train, y_test = preprocessor.preprocess_pipeline()
    
    if X_train is not None:
        print("Preprocessing test successful!")
        print(f"Training set shape: {X_train.shape}")
        print(f"Testing set shape: {X_test.shape}")
