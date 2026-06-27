from pydantic import BaseModel


class LoanRequest(BaseModel):
    profile_id: int
    requested_amount: float