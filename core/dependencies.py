from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from bson import ObjectId
import os
from dotenv import load_dotenv

from db.mongo import users_collection, card_collection
from controller.user_controller import users_helper

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    cred_exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No autenticado",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str | None = payload.get("sub")
        if not user_id or not ObjectId.is_valid(user_id):
            raise cred_exc
    except JWTError:
        raise cred_exc

    user = await users_collection.find_one({"_id": ObjectId(user_id)})
    if not user:
        raise cred_exc

    return users_helper(user)

"""con la funcion get_current_user solo valido que el usuario este registrado correctamente, que tenga un token valido y nada mas, es decir, con ese token puedo obtener todos los productos y no solo el del usuario logado. para verificar unicamente los del usuario en cuestion, necesito la funcion de abajo"""

async def get_card_owner_or_admin(card_id: str, user=Depends(get_current_user)):
    card = await card_collection.find_one({"_id": ObjectId(card_id)})
    if not card:
        raise HTTPException(404, "Card no encontrada")

    if user.role != "admin" and str(card["owner_id"]) != user.id:
        raise HTTPException(403, "No autorizado")

    return card