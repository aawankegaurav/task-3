from sqlalchemy.orm import Session

from app.services.analysis_service import calculate_financial_score


def check_loan_eligibility(profile_id: int, requested_amount: float, db: Session):

    report = calculate_financial_score(profile_id, db)

    if report is None:
        return None

    score = report["financial_score"]

    if score >= 90:
        max_amount = 2000000

    elif score >= 80:
        max_amount = 1500000

    elif score >= 70:
        max_amount = 1000000

    elif score >= 60:
        max_amount = 500000

    else:
        max_amount = 0

    eligible = requested_amount <= max_amount

    if eligible:
        status = "Eligible"
    else:
        status = "Not Eligible"

    return {

        "business_name": report["business_name"],

        "financial_score": score,

        "requested_amount": requested_amount,

        "recommended_amount": max_amount,

        "status": status,

        "risk": report["risk"],

        "loan_readiness": report["loan_readiness"]

    }