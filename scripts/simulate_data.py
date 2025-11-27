import pandas as pd
import numpy as np
import os

# Ensure the data folder exists
data_dir = os.path.join(os.path.dirname(__file__), '../data')
os.makedirs(data_dir, exist_ok=True)

# Simulate health data
data = {
    'timestamp': pd.date_range(start='2023-10-01', periods=100, freq='min'),  # changed 'T' to 'min'
    'heart_rate': np.random.randint(60, 100, 100),
    'blood_oxygen': np.random.randint(90, 100, 100),
    'activity_level': np.random.choice(['low', 'moderate', 'high'], 100)
}

df = pd.DataFrame(data)

# Save CSV
csv_path = os.path.join(data_dir, 'simulated_health_data.csv')
df.to_csv(csv_path, index=False)
print(f'Simulated data saved to {csv_path}')
