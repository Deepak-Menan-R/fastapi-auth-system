from fastapi import Response, HTTPException
import uuid
from app.core.security import hash_password, verify_password

fake_db = {}
sessions = {}

def register_user(user):
    hashed_pw = hash_password(user.password)
    fake_db[user.email] = hashed_pw
    return {"msg": "User registered"}

def login_user(user, response: Response):
    stored_pw = fake_db.get(user.email)

    if not stored_pw or not verify_password(user.password, stored_pw):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    session_id = str(uuid.uuid4())
    sessions[session_id] = user.email

    response.set_cookie(key="session_id", value=session_id, httponly=True)

    return {"msg": "Login successful"}