from fastapi import FastAPI
import time
from app.api.routes import auth

app = FastAPI(title="Auth Service")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])

@app.get("/")
def root():
    return {"message": "Auth service running"}

@app.get("/health")
def health():
    current_time = time.strftime("%Y-%m-%d %H:%M:%S")
    return {"message": f"Service is healthy {current_time}"}