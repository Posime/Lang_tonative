from fastapi import APIRouter
router= APIRouter()

@router.get('/{id}/status')
async def job_status():
  return {}

@router.get('/{id}/result')
async def job_result():
  return {}