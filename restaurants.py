from fastapi import APIRouter

router = APIRouter()

RESTAURANTS = [
    {
        'id': 1,
        'name': 'Spice Harbor',
        'cuisine': 'Indian',
        'rating': 4.8,
        'delivery_time': '25 min',
        'price_level': '$$',
        'description': 'Bold spices and house specials.'
    },
    {
        'id': 2,
        'name': 'Green Bowl',
        'cuisine': 'Healthy',
        'rating': 4.6,
        'delivery_time': '20 min',
        'price_level': '$',
        'description': 'Fresh bowls and wholesome meals.'
    },
    {
        'id': 3,
        'name': 'Fire & Taste',
        'cuisine': 'Burger',
        'rating': 4.7,
        'delivery_time': '18 min',
        'price_level': '$$',
        'description': 'Crispy burgers and loaded fries.'
    },
]


@router.get('/')
def list_restaurants():
    return RESTAURANTS
