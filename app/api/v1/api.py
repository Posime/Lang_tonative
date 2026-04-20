from fastapi import APIRouter
from app.api.v1.services import job, upload, languages,translate,models


api_router = APIRouter()

api_router.include_router(upload.router, prefix="/upload", tags=["Uploads"])
api_router.include_router(job.router, prefix="/job", tags=["Jobs"])
api_router.include_router(languages.router, prefix="/languages", tags=["Metadata"])
api_router.include_router(translate.router,prefix="/translate", tags=["Translation"])
api_router.include_router(models.router, prefix="/models", tags=["Models"])