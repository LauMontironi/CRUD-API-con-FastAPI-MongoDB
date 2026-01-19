import os
from passlib.context import CryptContext
from dotenv import load_dotenv

from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCES_TOKEN= int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash_password(password:str):
    #hashear el password con bcrypt
    return pwd_context.hash(password)
    
## crear una funcion que me permita comparar el hash de mi contrasña con la almacenada en BBDD 

def verify_password(plaintext_password:str, hashed_password:str):
    #verificar que una contraseña en texto plano no coincida con su hash
    return pwd_context.verify(plaintext_password, hashed_password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCES_TOKEN)
    to_encode["exp"] = expire
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)