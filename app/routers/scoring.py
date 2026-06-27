from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.analysis_service import calculate_financial_score

router = APIRouter(
    prefix="/financial-score",
    tags=["Financial Score"]
)


@router.get("/{profile_id}")
def get_score(profile_id: int, db: Session = Depends(get_db)):

    result = calculate_financial_score(profile_id, db)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return result