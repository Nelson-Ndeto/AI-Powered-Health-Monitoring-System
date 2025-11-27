from flask import Flask, render_template
import pandas as pd
import joblib
import os

app = Flask(__name__)

# Determine paths relative to this script
script_dir = os.path.dirname(__file__)
data_path = os.path.join(script_dir, '../data/simulated_health_data.csv')
model_path = os.path.join(script_dir, '../models/anomaly_detection_model.pkl')

# Check if model exists
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model not found. Please run train_model.py first. Expected at: {model_path}")

# Load model and data
model = joblib.load(model_path)
df = pd.read_csv(data_path)

@app.route('/')
def home():
    latest = df.iloc[-1]
    features = latest[['heart_rate','blood_oxygen']].values.reshape(1,-1)
    status = 'Anomaly' if model.predict(features)[0]==-1 else 'Normal'
    data = {
        'heart_rate': latest['heart_rate'],
        'blood_oxygen': latest['blood_oxygen'],
        'activity_level': latest['activity_level'],
        'status': status
    }
    return render_template('index.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)
