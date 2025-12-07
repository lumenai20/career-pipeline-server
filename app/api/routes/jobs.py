from fastapi import APIRouter
from app.models import JobCreateRequest

router = APIRouter()

@router.post("/create")
async def create_job(request: JobCreateRequest):
    print(request)
    return {"jobUrl": request.jobUrl, "status": "received"}
