from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from src.core.database import SessionLocal, ScanRecord
from src.core.analyzer import CodeAnalyzer
import hashlib

router = APIRouter()
analyzer = CodeAnalyzer()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/analyze")
async def analyze_file(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    code_text = content.decode("utf-8")
    
    file_hash = hashlib.md5(content).hexdigest()
    
    existing_scan = db.query(ScanRecord).filter(ScanRecord.file_hash == file_hash).first()
    if existing_scan:
        return {"source": "database", "data": existing_scan.result}

    analysis_result = analyzer.analyze_code(code_text)
    
    new_record = ScanRecord(
        filename=file.filename,
        file_hash=file_hash,
        result=analysis_result
    )
    db.add(new_record)
    db.commit()
    
    return {"source": "ai", "data": analysis_result}