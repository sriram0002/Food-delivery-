CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  full_name VARCHAR(255) NOT NULL,
  hashed_password VARCHAR(255) NOT NULL,
  role VARCHAR(50) DEFAULT 'customer',
  is_verified BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE restaurants (
  id SERIAL PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  cuisine VARCHAR(100) NOT NULL,
  rating NUMERIC(2,1) DEFAULT 0.0,
  owner_id INTEGER REFERENCES users(id)
);

CREATE TABLE food_items (
  id SERIAL PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  description TEXT,
  price NUMERIC(10,2) NOT NULL,
  calories INTEGER DEFAULT 0,
  protein NUMERIC(6,2) DEFAULT 0.0,
  carbs NUMERIC(6,2) DEFAULT 0.0,
  fat NUMERIC(6,2) DEFAULT 0.0,
  sugar NUMERIC(6,2) DEFAULT 0.0,
  restaurant_id INTEGER REFERENCES restaurants(id)
);

CREATE TABLE orders (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  restaurant_id INTEGER REFERENCES restaurants(id),
  total_amount NUMERIC(10,2) DEFAULT 0.0,
  status VARCHAR(50) DEFAULT 'pending',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
