from app.database import Base, engine
from app.models import User, Restaurant, FoodItem, Order

Base.metadata.create_all(bind=engine)
print('Database initialized')
