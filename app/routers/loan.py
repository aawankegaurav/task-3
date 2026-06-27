from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.loan import LoanRequest
from app.services.loan_service import check_loan_eligibility

router = APIRouter(
    prefix="/loan",
    tags=["Loan Eligibility"]
)


@router.post("/check")
def check_loan(data: LoanRequest, db: Session = Depends(get_db)):

    result = check_loan_eligibility(
        data.profile_id,
        data.requested_amount,
        db
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Profile Not Found"
        )

    return result