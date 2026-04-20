from fastapi import FastAPI,APIRouter
from pydantic import BaseModel
from enum import Enum
router = APIRouter()

class Code(str, Enum):
  auto = 'auto'
  english = 'en'
  Igbo = 'ig'
  Yoruba = ''
  Hausa = ''
  Efik = 'ef'
  Nigerian-Pidgin = ''
  Ewe = ''
  Wolof = ''
  Amharic = ''
  Swahili = ''
  Luo = ''
  Lisoga = ''
  Kinyarwanda = ''
  Kikuyu = ''
  Chichewa = ''


class Language(BaseModel):
  name: str
  code: Code


@router.get('/languages')
async def get_lang():
  return {}
