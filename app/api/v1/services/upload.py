import pandas as pd
import io
import os
import uuid
from fastapi import APIRouter,UploadFile,File,HTTPException,status
from app.core.config import settings

router= APIRouter()
max_file_size = 5*1024*1024
os.makedirs(settings.TEMP_STORAGE_PATH, exist_ok=True)

@router.post('/api/v1/upload')
async def upload_csv(file: UploadFile = File(...)):
  #TYPE
  if file.content_type != 'csv':
    raise HTTPException(status_code=400, detail=f'File must be CSV. received a {file.content_type}')
  
  #SIZE
  file.file.seek(0, io.SEEK_END)
  size = file.file.tell()
  await file.seek(0)

  if size > max_file_size:
    raise HTTPException(status_code=status.HTTP_413_CONTENT_TOO_LARGE, detail=f'reduce your file size to below {max_file_size}MB')
  
  
  #CONTENT
  file_content = await file.read()
  try:
    df= pd.read_csv(io.BytesIO(file_content), nrows=5,encoding='utf-8')
    column_header = df.columns.tolist()
  except UnicodeDecodeError:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f'please upload a UTF-8 encoded CSV')
  except Exception:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='file content is corrupted or not a valid CSV structure.')
  finally:
    await file.seek(0)

  file_id = str(uuid.uuid4())

  save_path = os.path.join(settings.TEMO_STORAGE_PATH, f'{file_id}.csv')
  with open(save_path, "wb") as buffer:
        while chunk := await file.read(1024 * 1024):  # 1MB chunks
            buffer.write(chunk)

  return {
        "file_id": file_id,
        "filename": file.filename,
        "size": size,
        "headers_extracted": column_header,
        "total_columns": len(df.columns),
        "columns": list(df.columns),
        "status": "Validated Successfully"
  }