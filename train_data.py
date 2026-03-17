import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Load sensor data from CSV
data = pd.read_csv('data/sensor_data.csv')

# Create the Isolation Forest model
model = IsolationForest(contamination=0.2, random_state=42)

# Fit the model on the sensor data
model.fit(data)

# Save the trained model to a file
joblib.dump(model, 'stress_model.pkl')

print("Model trained and saved successfully!")