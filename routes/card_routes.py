from controller import cards_controller
from fastapi import APIRouter, Depends
from model.card_model import Card, CardCreate, CardUpdate
from core.dependencies import get_card_owner_or_admin

router = APIRouter()

@router.get("/")
async def get_cards():
    return await cards_controller.get_cards()

@router.get("/{card_id}", status_code=200)
async def get_by_id(card_id:str, card=Depends(get_card_owner_or_admin)):
    return await cards_controller.get_by_id(card_id)

@router.delete('/{card_id}', status_code=200)
async def delete_card(card_id:str):
    return await cards_controller.delete_card(card_id)

@router.post('/', status_code=200)
async def create_card(card:CardCreate):
    return await cards_controller.create_card(card)

@router.put('/{card_id}', status_code=200)
async def update_card(card_id:str, card:CardUpdate):
    return await cards_controller.update_card(card_id,card)