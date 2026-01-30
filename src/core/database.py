from sqlalchemy import create_engine, Column, Integer, String, JSON, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime
import os
import time
from sqlalchemy.exc import OperationalError

DATABASE_URL = "postgresql://admin:12345@db:5432/sentinel_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class ScanRecord(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    file_hash = Column(String) 
    result = Column(JSON)      
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

def init_db():
    """Veritabanı hazır olana kadar bekleyen ve tabloları oluşturan fonksiyon."""
    retries = 5
    while retries > 0:
        try:
            Base.metadata.create_all(bind=engine)
            print("✅ Veritabanı bağlantısı başarılı ve tablolar oluşturuldu.")
            return 
        except OperationalError:
            retries -= 1
            print(f"⏳ Veritabanı henüz hazır değil, bekleniyor... (Kalan deneme: {retries})")
            time.sleep(3) 
    
    print("❌ Veritabanına bağlanılamadı. Uygulama başlatılamıyor.")
    raise Exception("Database connection failed after retries")