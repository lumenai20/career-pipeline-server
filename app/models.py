from pydantic import BaseModel

class JobCreateRequest(BaseModel):
    jobUrl: str
