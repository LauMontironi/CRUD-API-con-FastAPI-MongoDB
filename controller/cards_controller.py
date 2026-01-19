from fastapi import HTTPException
from db.mongo import card_collection
from bson import ObjectId
from model.card_model import Card, CardCreate, CardUpdate
from datetime import datetime, timezone

##el created at y el updated me salian como extended json y no se leen bien asique tuve que formatear con esta funcion primero :

def parse_dt(value):
    # Caso normal: ya es datetime (lo ideal)
    if isinstance(value, datetime):
        return value

    # Caso Extended JSON: {"$date": "...Z"}
    if isinstance(value, dict) and "$date" in value:
        return datetime.fromisoformat(value["$date"].replace("Z", "+00:00"))

    # Caso string ISO
    if isinstance(value, str):
        return datetime.fromisoformat(value.replace("Z", "+00:00"))

    return None

"""es porque en mi mongo como inserte los datos de golpe salieron asi :

owner_id:
Object
$oid:
"65a7f0a1f0a1f0a1f0a1f0a1"
created_at:
Object
$date:
"2026-01-15T11:00:00Z"
updated_at:
Object 
y esos $date etc son los que dan problema """

def card_helper(card: dict) -> Card:
    return Card(
        id=str(card["_id"]),
        title=card["title"],
        description=card["description"],
        status=card["status"],
        labels=card["labels"],
        owner_id=str(card["owner_id"]),
        created_at=parse_dt(card.get("created_at")),
        updated_at=parse_dt(card.get("updated_at")),
    )


async def get_cards():
    try:
        result = await card_collection.find({}).to_list(length=None)
        # print(type(result[0].get("created_at")), result[0].get("created_at"))
        return [card_helper(card) for card in result]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    
"""La linea [return card_helper(item) for item in result] es lo mismo que hacer esto :

parsed_cards = []

for card in cards:
    parsed_cards.append(card_helper(card))

return parsed_cards

"""

async def get_by_id(card_id:str):
    if not ObjectId.is_valid(card_id):
        raise HTTPException(status_code=400, detail="ID del libro no es valido")
    try:
        result = await card_collection.find_one({"_id": ObjectId(card_id)})
        if result is None:
            raise HTTPException(status_code=404, detail="Card no encontrada")
        return card_helper(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    
"""
async def delete_card(card_id:str):
    if not ObjectId.is_valid(card_id):
        raise HTTPException(status_code=400, detail="ID del libro no es valido")
    try:
        result = await card_collection.delete_one({"_id": ObjectId(card_id)})

        if not result.deleted_count == 1:
            raise HTTPException(status_code=409, detail="Card no borrada, intentelo de nuevo")
        return {'msg': f'La card con id {card_id}  ha sido borrada exitosamente'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
"""
"""Como quiero que ademas del id me diga que tarea se ha eliminado, usare find_one_and_delete"""

async def delete_card(card_id: str):
    if not ObjectId.is_valid(card_id):
        raise HTTPException(status_code=400, detail="ID de card no es válido")

    try:
        deleted_card = await card_collection.find_one_and_delete(
            {"_id": ObjectId(card_id)}
        )

        if not deleted_card:
            raise HTTPException(status_code=404, detail="Card no encontrada")

        return {
            "msg": f"La card con id {card_id} y título '{deleted_card['title']}' ha sido borrada exitosamente"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    
    """1) Con find_one_and_delete NO existe deleted_count"""

async def create_card(card:CardCreate):
    try:
        new_card= card.model_dump()
        new_card["owner_id"] = ObjectId(new_card["owner_id"])
        new_card["created_at"] = datetime.now(timezone.utc)
        new_card["updated_at"] = datetime.now(timezone.utc)
        result= await card_collection.insert_one(new_card)
        create_card = await card_collection.find_one({'_id':result.inserted_id})
        return card_helper(create_card)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")


async def update_card(card_id: str, card: CardUpdate):
    try:
        if not ObjectId.is_valid(card_id):
            raise HTTPException(status_code=400, detail="ID de card no es válido")

        data = card.model_dump()
        data["updated_at"] = datetime.now(timezone.utc)

        result = await card_collection.update_one(
            {"_id": ObjectId(card_id)},
            {"$set": data}
        )

        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Card no encontrada")

        if result.modified_count == 0:
            raise HTTPException(status_code=400, detail="No se realizaron cambios")

        card_updated = await card_collection.find_one({"_id": ObjectId(card_id)})
        return card_helper(card_updated)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")