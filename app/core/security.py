from fastapi import HTTPException, Cookie

def hash_password(password: str):
    return password

def verify_password(plain, hashed):
    return plain == hashed

def get_current_user(session_id: str = Cookie(None)):
    from app.services import auth_service
    if not session_id or session_id not in auth_service.sessions:
        raise HTTPException(status_code=401, detail="Not authenticated")

    return auth_service.sessions[session_id]