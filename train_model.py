
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load cleaned dataset
df = pd.read_csv("dataset/cleaned_network_traffic.csv")

# 2. Create congestion labels
df["congestion"] = (
    (df["latency_ms"] > 100) |
    (df["packet_loss"] > 1)
).astype(int)

# 3. Select input features
X = df[["upload_mb", "download_mb"]]

# 4. Select target
y = df["congestion"]

# 5. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)

# 6. Create model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# 7. Train model
model.fit(X_train, y_train)

# 8. Make predictions
predictions = model.predict(X_test)

# 9. Evaluate model
print("Model Accuracy:", accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# 10. Save model
joblib.dump(model, "models/congestion_model.pkl")

print("\nModel saved successfully!")
  