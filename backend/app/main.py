from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import password
from .routers import password

app = FastAPI(title="Password Management API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # your React app
    allow_credentials=True,
    allow_methods=["*"],   # allow all HTTP methods
    allow_headers=["*"],   # allow all headers
)

app.include_router(password.router)

@app.get("/")
def root():
    return {"message": "Quantum Password Generator API is running 🚀"}