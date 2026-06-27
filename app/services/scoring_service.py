def calculate_score(msme, cash_flow):

    score = 0

    # 1. Profit Margin
    profit_margin = (cash_flow / msme["monthly_income"]) * 100

    # 2. Expense Ratio
    expense_ratio = (msme["monthly_expense"] / msme["monthly_income"]) * 100

    # Cash Flow (20)
    if cash_flow >= 300000:
        score += 20
    elif cash_flow >= 150000:
        score += 15
    else:
        score += 8

    # Profit Margin (15)
    if profit_margin >= 30:
        score += 15
    elif profit_margin >= 20:
        score += 10
    else:
        score += 5

    # Expense Ratio (10)
    if expense_ratio <= 60:
        score += 10
    elif expense_ratio <= 75:
        score += 7
    else:
        score += 3

    # GST Turnover (15)
    if msme["gst_turnover"] >= 8000000:
        score += 15
    elif msme["gst_turnover"] >= 5000000:
        score += 10
    else:
        score += 5

    # UPI Collection (10)
    if msme["upi_collection"] >= 300000:
        score += 10
    elif msme["upi_collection"] >= 150000:
        score += 7
    else:
        score += 4

    # Average Bank Balance (10)
    if msme["average_bank_balance"] >= 500000:
        score += 10
    elif msme["average_bank_balance"] >= 200000:
        score += 7
    else:
        score += 4

    # Employee Stability (10)
    if msme["employee_count"] >= 20:
        score += 10
    elif msme["employee_count"] >= 10:
        score += 7
    else:
        score += 4

    # Loan History (10)
    if msme["loan_status"] == "Good":
        score += 10
    elif msme["loan_status"] == "Average":
        score += 7
    else:
        score += 3

    return score