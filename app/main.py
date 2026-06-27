from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.models.msme import MSMEProfile
from app.models.financial import FinancialData
from app.models.transaction import  Transaction
from app.models.loan import LoanHistory
from app.routers import msme
from app.routers.financial import router as financial_router


Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(msme.router)

app.include_router(financial_router)

@app.get("/")
def home():
    return {"message": "Financial Health API Running"}