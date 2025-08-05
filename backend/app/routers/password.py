from fastapi import APIRouter, Query
from app.services import quantum_rng, classical_rng

router = APIRouter(prefix="/password", tags=["Password Generator"])

@router.get("/generate")
def generate_password(
    length: int = Query(16, ge=8, le=32),
    mode: str = Query("quantum", regex="^(quantum|classical)$"),
):
    if mode == "quantum":
        password = quantum_rng.generate_password(length)
    else:
        password = classical_rng.generate_password(length)
    
    return {"mode": mode, "password": password}