import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Load dataset
df = pd.read_csv("weather_flight_risk_dataset_1000.csv")

# 4 input features
X = df[[
    "temperature",
    "wind_speed",
    "visibility",
    "humidity"
]]

# Output/target column
y = df["risk"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LogisticRegression(max_iter=1000)

# Train model
model.fit(X_train, y_train)

# Save new model
with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model trained successfully!")
print("Number of features:", model.n_features_in_)
print("Model saved as model.pkl")