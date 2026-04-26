from fastapi import Response, HTTPException
from app.core.security import hash_password, verify_password
from app.core.security import create_access_token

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

    token = create_access_token({"sub": user.email})

    return {"access_token": token, "token_type": "bearer"}