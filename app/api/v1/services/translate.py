from fastapi import APIRouter
router= APIRouter()

@router.post('/api/v1/translate')
async def translate():
  return {}