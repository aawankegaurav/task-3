import random
import pandas as pd

business_types = [
    "Retail",
    "Manufacturing",
    "Restaurant",
    "Medical",
    "Electronics",
    "Textile",
    "Pharmacy",
    "Furniture",
    "Hardware",
    "Dairy"
]

loan_status_list = [
    "Good",
    "Average",
    "Poor"
]

data = []

for i in range(1, 101):

    income = random.randint(200000, 1500000)

    expense = random.randint(100000, income - 50000)

    gst = random.randint(3000000, 20000000)

    upi = random.randint(50000, 700000)

    bank = random.randint(50000, 1000000)

    employees = random.randint(2, 50)

    age = random.randint(1, 20)

    loan = random.choice(loan_status_list)

    cash_flow = income - expense

    score = 50

    if cash_flow > 300000:
        score += 15

    if gst > 10000000:
        score += 10

    if upi > 300000:
        score += 10

    if bank > 300000:
        score += 10

    if employees > 15:
        score += 10

    if age > 5:
        score += 10

    if loan == "Good":
        score += 15
    elif loan == "Average":
        score += 8

    score = min(score, 100)

    data.append({
        "msme_id": i,
        "business_name": f"Business {i}",
        "business_type": random.choice(business_types),
        "monthly_income": income,
        "monthly_expense": expense,
        "gst_turnover": gst,
        "upi_collection": upi,
        "average_bank_balance": bank,
        "employee_count": employees,
        "business_age": age,
        "loan_status": loan,
        "financial_score": score
    })

df = pd.DataFrame(data)

df.to_csv("data/training_data.csv", index=False)

print("100 MSME records generated successfully!")