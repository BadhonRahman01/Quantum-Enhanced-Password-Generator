# backend/app/__init__.py
# This file makes the folder a Python package.
from fastapi import FastAPI

app = FastAPI()

from .routers import password
app.include_router(password.router)