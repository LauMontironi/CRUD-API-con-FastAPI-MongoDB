from fastapi import FastAPI
from routes import users_routes, card_routes, auth_routes


app = FastAPI()

# Rutas de acceso 
app.include_router(users_routes.router, prefix="/users", tags=['Users'])

app.include_router(card_routes.router, prefix="/card", tags=['Card'])

app.include_router(auth_routes.router, prefix="/auth", tags=['login'])