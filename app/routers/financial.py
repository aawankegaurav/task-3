from fastapi import APIRouter

from app.services.analysis_service import get_msme, calculate_cash_flow
from app.services.risk_service import risk
from app.services.loan_service import loan
from app.services.ai_service import generate_summary
from app.ml.predict import predict_score

router = APIRouter(
    prefix="/financial",
    tags=["Financial"]
)


@router.get("/{msme_id}")
def financial_health(msme_id: int):

    msme = get_msme(msme_id)

    if not msme:
        return {"message": "MSME Not Found"}

    cash_flow = calculate_cash_flow(msme)

    score = predict_score(msme)

    profit_margin = (cash_flow / msme["monthly_income"]) * 100
    expense_ratio = (msme["monthly_expense"] / msme["monthly_income"]) * 100

    summary = generate_summary(msme, score)

    return {
        "business_name": msme["business_name"],
        "cash_flow": cash_flow,
        "profit_margin": round(profit_margin, 2),
        "expense_ratio": round(expense_ratio, 2),
        "financial_score": score,
        "risk": risk(score),
        "loan": loan(score),
        "summary": summary
    }