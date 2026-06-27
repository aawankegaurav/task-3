from pydantic import BaseModel


class FinancialDataCreate(BaseModel):
    profile_id: int
    monthly_revenue: float
    monthly_expenses: float
    upi_income: float
    upi_expenses: float
    gst_filed: bool
    employees: int