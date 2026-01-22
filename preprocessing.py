import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess_data(csv_path):
    # Load data
    df = pd.read_csv(csv_path)

    # Drop non-useful columns (like CustomerID if present)
    if "CustomerID" in df.columns:
        df = df.drop(columns=["CustomerID"])

    # Encode categorical columns (e.g., Gender)
    df = pd.get_dummies(df, drop_first=True)

    # Scale features
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(df)

    return  scaled_features, df.columns 
