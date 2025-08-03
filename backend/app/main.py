from fastapi import FastAPI
from .routers import password

app = FastAPI(title="Password Management API", version="1.0.0")

app.include_router(password.router)

@app.get("/")
def root():
    return {"message": "Quantum Password Generator API is running 🚀"}