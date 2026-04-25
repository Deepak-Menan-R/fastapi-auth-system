from fastapi import APIRouter, Depends
from app.schemas.user import UserCreate, UserLogin
from app.services.auth_service import register_user, login_user

router = APIRouter()

@router.post("/register")
def register(user: UserCreate):
    return register_user(user)

@router.post("/login")
def login(user: UserLogin):
    return login_user(user)

@router.get("/protected")
def protected_route(current_user: str = Depends(login_user)):
    return {"message": f"Hello, {current_user}! This is a protected route."}