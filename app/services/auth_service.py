from app.core.security import hash_password, verify_password, create_access_token

fake_db = {}

def register_user(user):
    hashed_pw = hash_password(user.password)
    fake_db[user.email] = hashed_pw
    return {"msg": "User registered"}

def login_user(user):
    stored_pw = fake_db.get(user.email)

    if not stored_pw or not verify_password(user.password, stored_pw):
        return {"error": "Invalid credentials"}

    token = create_access_token({"sub": user.email})
    return {"access_token": token}