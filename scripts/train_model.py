import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib
import os

# Determine paths relative to this script
script_dir = os.path.dirname(__file__)
data_path = os.path.join(script_dir, '../data/simulated_health_data.csv')
model_dir = os.path.join(script_dir, '../models')
os.makedirs(model_dir, exist_ok=True)

# Check if data file exists
if not os.path.exists(data_path):
    raise FileNotFoundError(f"Data file not found. Please run simulate_data.py first. Expected at: {data_path}")

# Load data
df = pd.read_csv(data_path)

# Train anomaly detection model
model = IsolationForest(contamination=0.1, random_state=42)
df['anomaly'] = model.fit_predict(df[['heart_rate', 'blood_oxygen']])
df['anomaly'] = df['anomaly'].apply(lambda x: 1 if x == -1 else 0)

# Save trained model
model_path = os.path.join(model_dir, 'anomaly_detection_model.pkl')
joblib.dump(model, model_path)
print(f'Model trained and saved to {model_path}')
