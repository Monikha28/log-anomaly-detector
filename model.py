import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import IsolationForest

# Load the cleaned CSV
df = pd.read_csv('weblog_with_anomalies.csv')

# Encode HTTP Method
le_method = LabelEncoder()
df['Method_encoded'] = le_method.fit_transform(df['Method'])

# Convert Status to numeric
df['Status'] = pd.to_numeric(df['Status'], errors='coerce')

# Create Endpoint Length feature
df['Endpoint_length'] = df['Endpoint'].apply(lambda x: len(str(x)))

# Select features
features = df[['Method_encoded', 'Status', 'Endpoint_length']].dropna()

# Train Isolation Forest
model = IsolationForest(contamination=0.1, random_state=42)
model.fit(features)

# Predict anomalies
df = df.loc[features.index]
df['Anomaly'] = model.predict(features)  # -1 = anomaly, 1 = normal

# Save model and results
import joblib
joblib.dump(model, 'anomaly_model.pkl')
df.to_csv('weblog_with_anomalies.csv', index=False)
