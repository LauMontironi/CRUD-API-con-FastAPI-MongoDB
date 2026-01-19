from fastapi import HTTPException
from core.security import verify_password, create_access_token
from db.mongo import users_collection


async def login_route(data: dict):
    email = data.get("email")
    password = data.get("password")

    user = await users_collection.find_one({"email": email})
    if not user:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    if not verify_password(password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    token = create_access_token({"sub": str(user["_id"]), "role": user["role"]})

    return {"access_token": token, "token_type": "bearer"}