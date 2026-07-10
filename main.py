from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.routes.auth import router as auth_router
from app.routes.orders import router as orders_router
from app.routes.ai import router as ai_router
from app.routes.restaurants import router as restaurants_router

app = FastAPI(title='FoodVerse AI API', version='1.0.0')
init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(auth_router, prefix='/api/auth', tags=['auth'])
app.include_router(orders_router, prefix='/api/orders', tags=['orders'])
app.include_router(ai_router, prefix='/api/ai', tags=['ai'])
app.include_router(restaurants_router, prefix='/api/restaurants', tags=['restaurants'])

@app.get('/health')
def health_check():
    return {'status': 'ok', 'service': 'foodverse-ai'}
