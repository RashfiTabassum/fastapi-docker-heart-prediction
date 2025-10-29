# model/model_run.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os


# Load dataset
data_path = os.path.join(os.path.dirname(__file__), "../data/heart.csv")
df = pd.read_csv(data_path)

# Split data
X = df.drop("target", axis=1)
y = df["target"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train simple model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"✅ Model trained! Accuracy: {acc:.2f}")

# Save model
model_path = os.path.join(os.path.dirname(__file__), "heart_model.joblib")
joblib.dump(model, model_path)
print(f"💾 Model saved at: {model_path}")
