from fastapi import APIRouter, HTTPException, status
from app.models import LoginRequest, TokenResponse
from app.users_db import fake_users_db
from app.security import verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest):
    user = next(
        (u for u in fake_users_db if u["email"] == data.email),
        None
    )

    if not user: 
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email password")
    
    if not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    
    token = create_access_token({"sub": user["email"]})

    return {"access_token": token}