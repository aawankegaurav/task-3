import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load dataset
df = pd.read_csv("data/training_data.csv")

# Convert loan status to numeric
loan_mapping = {
    "Poor": 0,
    "Average": 1,
    "Good": 2
}

df["loan_status"] = df["loan_status"].map(loan_mapping)

# Features
X = df[
    [
        "monthly_income",
        "monthly_expense",
        "gst_turnover",
        "upi_collection",
        "average_bank_balance",
        "employee_count",
        "business_age",
        "loan_status",
    ]
]

# Target
y = df["financial_score"]

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# Save model
joblib.dump(model, "app/ml/financial_model.pkl")

print("Model trained successfully!")