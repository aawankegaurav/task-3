from fastapi import APIRouter

router = APIRouter(
    prefix="/msme",
    tags=["MSME"]
)


@router.get("/")
def test():
    return {"message": "MSME Router Working"}