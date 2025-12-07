from fastapi import FastAPI
from app.models import JobCreateRequest

from app.api.routes import jobs

app = FastAPI()

app.include_router(jobs.router)
