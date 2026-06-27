import joblib

model = joblib.load("app/ml/financial_model.pkl")


def predict_score(msme):

    loan_map = {
        "Poor": 0,
        "Average": 1,
        "Good": 2
    }

    features = [[
        msme["monthly_income"],
        msme["monthly_expense"],
        msme["gst_turnover"],
        msme["upi_collection"],
        msme["average_bank_balance"],
        msme["employee_count"],
        msme["business_age"],
        loan_map[msme["loan_status"]]
    ]]

    prediction = model.predict(features)

    return round(float(prediction[0]), 2)