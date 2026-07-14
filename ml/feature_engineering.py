"""
Feature engineering module for AQI prediction
Creates additional features from existing data to improve model performance
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FeatureEngineer:
    """Class for engineering features for AQI prediction"""
    
    def __init__(self):
        """Initialize the feature engineer"""
        self.polynomial_features = PolynomialFeatures(degree=2, include_bias=False)
        
    def create_lag_features(self, df, columns, lags=[1, 2, 3, 7]):
        """
        Create lag features for time series data
        
        Args:
            df: Input DataFrame
            columns: List of columns to create lags for
            lags: List of lag periods
        
        Returns:
            DataFrame with lag features
        """
        try:
            df = df.copy()
            df = df.sort_values('date')
            
            for col in columns:
                for lag in lags:
                    df[f'{col}_lag_{lag}'] = df[col].shift(lag)
            
            # Fill NaN values created by lagging
            df.fillna(method='bfill', inplace=True)
            df.fillna(method='ffill', inplace=True)
            
            logger.info(f"Lag features created for columns: {columns}")
            return df
            
        except Exception as e:
            logger.error(f"Error creating lag features: {e}")
            return df
    
    def create_rolling_features(self, df, columns, windows=[3, 7, 14]):
        """
        Create rolling window features
        
        Args:
            df: Input DataFrame
            columns: List of columns to create rolling features for
            windows: List of window sizes
        
        Returns:
            DataFrame with rolling features
        """
        try:
            df = df.copy()
            df = df.sort_values('date')
            
            for col in columns:
                for window in windows:
                    df[f'{col}_rolling_mean_{window}'] = df[col].rolling(window=window).mean()
                    df[f'{col}_rolling_std_{window}'] = df[col].rolling(window=window).std()
                    df[f'{col}_rolling_max_{window}'] = df[col].rolling(window=window).max()
                    df[f'{col}_rolling_min_{window}'] = df[col].rolling(window=window).min()
            
            # Fill NaN values created by rolling windows
            df.fillna(method='bfill', inplace=True)
            df.fillna(method='ffill', inplace=True)
            
            logger.info(f"Rolling features created for columns: {columns}")
            return df
            
        except Exception as e:
            logger.error(f"Error creating rolling features: {e}")
            return df
    
    def create_interaction_features(self, df, feature_pairs):
        """
        Create interaction features between pairs of variables
        
        Args:
            df: Input DataFrame
            feature_pairs: List of tuples containing feature pairs to interact
        
        Returns:
            DataFrame with interaction features
        """
        try:
            df = df.copy()
            
            for feat1, feat2 in feature_pairs:
                if feat1 in df.columns and feat2 in df.columns:
                    df[f'{feat1}_x_{feat2}'] = df[feat1] * df[feat2]
                    df[f'{feat1}_div_{feat2}'] = df[feat1] / (df[feat2] + 1e-8)  # Avoid division by zero
            
            logger.info(f"Interaction features created for {len(feature_pairs)} pairs")
            return df
            
        except Exception as e:
            logger.error(f"Error creating interaction features: {e}")
            return df
    
    def create_polynomial_features(self, df, columns, degree=2):
        """
        Create polynomial features
        
        Args:
            df: Input DataFrame
            columns: List of columns to create polynomial features for
            degree: Degree of polynomial features
        
        Returns:
            DataFrame with polynomial features
        """
        try:
            df = df.copy()
            
            # Select columns for polynomial features
            X_poly = df[columns]
            
            # Create polynomial features
            poly_features = self.polynomial_features.fit_transform(X_poly)
            
            # Get feature names
            feature_names = self.polynomial_features.get_feature_names_out(columns)
            
            # Create DataFrame with polynomial features
            poly_df = pd.DataFrame(poly_features, columns=feature_names)
            
            # Concatenate with original DataFrame
            df = pd.concat([df, poly_df], axis=1)
            
            logger.info(f"Polynomial features created (degree={degree})")
            return df
            
        except Exception as e:
            logger.error(f"Error creating polynomial features: {e}")
            return df
    
    def create_seasonal_features(self, df):
        """
        Create seasonal features based on date
        
        Args:
            df: Input DataFrame (must have date column)
        
        Returns:
            DataFrame with seasonal features
        """
        try:
            df = df.copy()
            
            # Ensure date is datetime
            df['date'] = pd.to_datetime(df['date'])
            
            # Create seasonal features
            df['is_weekend'] = (df['date'].dt.dayofweek >= 5).astype(int)
            df['is_month_start'] = df['date'].dt.is_month_start.astype(int)
            df['is_month_end'] = df['date'].dt.is_month_end.astype(int)
            df['is_quarter_start'] = df['date'].dt.is_quarter_start.astype(int)
            df['is_quarter_end'] = df['date'].dt.is_quarter_end.astype(int)
            
            # Season indicator (based on month)
            df['season'] = df['date'].dt.month % 12 // 3 + 1  # 1=Winter, 2=Spring, 3=Summer, 4=Fall
            
            # Cyclical encoding for month and day
            df['month_sin'] = np.sin(2 * np.pi * df['date'].dt.month / 12)
            df['month_cos'] = np.cos(2 * np.pi * df['date'].dt.month / 12)
            df['day_sin'] = np.sin(2 * np.pi * df['date'].dt.day / 31)
            df['day_cos'] = np.cos(2 * np.pi * df['date'].dt.day / 31)
            
            logger.info("Seasonal features created")
            return df
            
        except Exception as e:
            logger.error(f"Error creating seasonal features: {e}")
            return df
    
    def create_pollution_indices(self, df):
        """
        Create composite pollution indices
        
        Args:
            df: Input DataFrame
        
        Returns:
            DataFrame with pollution indices
        """
        try:
            df = df.copy()
            
            # Primary pollutant index (weighted average of major pollutants)
            if all(col in df.columns for col in ['pm25', 'pm10', 'no2', 'so2', 'o3']):
                df['primary_pollutant_index'] = (
                    df['pm25'] * 0.4 +
                    df['pm10'] * 0.2 +
                    df['no2'] * 0.15 +
                    df['so2'] * 0.1 +
                    df['o3'] * 0.15
                )
            
            # PM ratio (PM2.5 / PM10)
            if 'pm25' in df.columns and 'pm10' in df.columns:
                df['pm_ratio'] = df['pm25'] / (df['pm10'] + 1e-8)
            
            # NO2 to SO2 ratio
            if 'no2' in df.columns and 'so2' in df.columns:
                df['no2_so2_ratio'] = df['no2'] / (df['so2'] + 1e-8)
            
            # Ozone to NO2 ratio
            if 'o3' in df.columns and 'no2' in df.columns:
                df['o3_no2_ratio'] = df['o3'] / (df['no2'] + 1e-8)
            
            logger.info("Pollution indices created")
            return df
            
        except Exception as e:
            logger.error(f"Error creating pollution indices: {e}")
            return df
    
    def create_weather_features(self, df):
        """
        Create weather-related features
        
        Args:
            df: Input DataFrame
        
        Returns:
            DataFrame with weather features
        """
        try:
            df = df.copy()
            
            # Temperature features
            if 'temperature' in df.columns:
                df['temp_squared'] = df['temperature'] ** 2
                df['temp_category'] = pd.cut(df['temperature'], 
                                            bins=[-np.inf, 10, 20, 30, np.inf],
                                            labels=[0, 1, 2, 3]).astype(int)
            
            # Humidity features
            if 'humidity' in df.columns:
                df['humidity_squared'] = df['humidity'] ** 2
                df['high_humidity'] = (df['humidity'] > 70).astype(int)
            
            # Wind features
            if 'wind_speed' in df.columns:
                df['wind_squared'] = df['wind_speed'] ** 2
                df['high_wind'] = (df['wind_speed'] > 15).astype(int)
            
            # Pressure features
            if 'pressure' in df.columns:
                df['pressure_category'] = pd.cut(df['pressure'],
                                                bins=[-np.inf, 1000, 1015, np.inf],
                                                labels=[0, 1, 2]).astype(int)
            
            # Combined weather index
            if all(col in df.columns for col in ['temperature', 'humidity', 'wind_speed']):
                df['weather_index'] = (
                    df['temperature'] * 0.4 +
                    df['humidity'] * 0.3 +
                    df['wind_speed'] * 0.3
                )
            
            logger.info("Weather features created")
            return df
            
        except Exception as e:
            logger.error(f"Error creating weather features: {e}")
            return df
    
    def feature_engineering_pipeline(self, df):
        """
        Complete feature engineering pipeline
        
        Args:
            df: Input DataFrame
        
        Returns:
            DataFrame with engineered features
        """
        try:
            df = df.copy()
            
            # Create seasonal features
            df = self.create_seasonal_features(df)
            
            # Create pollution indices
            df = self.create_pollution_indices(df)
            
            # Create weather features
            df = self.create_weather_features(df)
            
            # Create lag features for key pollutants
            pollutant_columns = ['pm25', 'pm10', 'no2', 'so2', 'o3', 'aqi']
            available_pollutant_columns = [col for col in pollutant_columns if col in df.columns]
            if available_pollutant_columns:
                df = self.create_lag_features(df, available_pollutant_columns)
            
            # Create rolling features for AQI
            if 'aqi' in df.columns:
                df = self.create_rolling_features(df, ['aqi'])
            
            # Create interaction features
            interaction_pairs = [
                ('temperature', 'humidity'),
                ('wind_speed', 'humidity'),
                ('pm25', 'wind_speed'),
                ('pm10', 'humidity')
            ]
            df = self.create_interaction_features(df, interaction_pairs)
            
            logger.info("Feature engineering pipeline completed successfully")
            logger.info(f"Final feature count: {df.shape[1]}")
            
            return df
            
        except Exception as e:
            logger.error(f"Error in feature engineering pipeline: {e}")
            return df


if __name__ == "__main__":
    # Test the feature engineer
    from data_preprocessing import DataPreprocessor
    
    # Load and preprocess data
    preprocessor = DataPreprocessor()
    df = preprocessor.load_data()
    df = preprocessor.clean_data(df)
    df = preprocessor.convert_date_column(df)
    
    # Apply feature engineering
    engineer = FeatureEngineer()
    df_engineered = engineer.feature_engineering_pipeline(df)
    
    print("Feature engineering test successful!")
    print(f"Original shape: {df.shape}")
    print(f"Engineered shape: {df_engineered.shape}")
