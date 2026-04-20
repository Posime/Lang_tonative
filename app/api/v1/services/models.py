from fastapi import APIRouter
router= APIRouter()

@router.get('/api/v1/models/{id}')
async def model(id):
  return {}
