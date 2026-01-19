from fastapi import HTTPException
from db.mongo import users_collection
from bson import ObjectId
from core.security import hash_password,pwd_context
from datetime import timezone, datetime

from model.user_model import User, UserCreate, UserUpdate



def users_helper(user:dict)->User:
    return User(
        id=str(user["_id"]),
        email=user["email"],
        username=user["username"],
        role=user["role"],
        is_active=user["is_active"],
        created_at=user["created_at"]
    )


async def get_users():
    try:
        result = await users_collection.find({}).to_list(length=None)
        return [users_helper(user) for user in result ]
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    

async def get_user_by_id(id_user:str):
    if not ObjectId.is_valid(id_user):
        raise HTTPException(status_code= 400, detail= "El id introducido no es valido")
    try:
        user= await users_collection.find_one({"_id":ObjectId(id_user)})
        if user :
            return users_helper(user)
        return None 


    except Exception as e:
         raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    
async def create_user(user: UserCreate):
    try:
        data = user.model_dump()
        data["hashed_password"] = pwd_context.hash(data.pop("password"))
        data["created_at"] = datetime.now(timezone.utc)

        result = await users_collection.insert_one(data)
        created = await users_collection.find_one({"_id": result.inserted_id})

        # devuelve sin hashed_password (con helper)
        return users_helper(created)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    
async def delete_user_by_id(id_user:str):
    if not ObjectId.is_valid(id_user):
        raise HTTPException(status_code= 400, detail= "El id introducido no es valido")      
    try:
        user_deleted= await users_collection.find_one_and_delete({"_id":ObjectId(id_user)})  
     
        if not user_deleted:
            raise HTTPException (status_code=404, detail= "no se ha eliminado ningun usuario, intentelo nuevamente")
        return {"msg": f"El usuario con id {id_user} y username {user_deleted['username']} ha sido borrado con exito"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    
async def update_user(id_user:str, user:UserUpdate):
    if not ObjectId.is_valid(id_user):
            raise HTTPException(status_code=400, detail= "El id del user no coincide")
    
    try:
        data = user.model_dump(exclude_none=True)
        result= await users_collection.update_one(
            {"_id":ObjectId(id_user)},
            {"$set":data}
        )
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        if result.modified_count == 0:
            raise HTTPException(status_code=400, detail="No se realizaron cambios")
        
        update = await users_collection.find_one({'_id': ObjectId(id_user)})
        return users_helper(update)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

"""async def update_user(id_user: str, user: UserUpdate):
    if not ObjectId.is_valid(id_user):
        raise HTTPException(status_code=400, detail="El id introducido no es válido")

    try:
        data = user.model_dump(exclude_none=True)

        # si viene password, lo convertimos a hashed_password
        if "password" in data:
            data["hashed_password"] = hash_password(data.pop("password"))

        data["updated_at"] = datetime.now(timezone.utc)  # si usas este campo

        result = await users_collection.update_one(
            {"_id": ObjectId(id_user)},
            {"$set": data}
        )

        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        if result.modified_count == 0:
            raise HTTPException(status_code=400, detail="No se realizaron cambios")

        updated = await users_collection.find_one({"_id": ObjectId(id_user)})
        return users_helper(updated)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")"""