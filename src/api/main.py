from fastapi import FastAPI
from src.api.routes import router
from src.core.database import init_db

app = FastAPI(title="Sentinel AI Pro API")

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(router)

@app.get("/")
def read_root():
    return {"status": "Sentinel AI API is running"}