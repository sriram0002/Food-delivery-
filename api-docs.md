# REST API Documentation

## Authentication
- POST /api/auth/register
  - Body: { email, full_name, password, role }
- POST /api/auth/login
  - Form data: username, password
- POST /api/auth/forgot-password
  - Body: { email, password }

## Orders
- GET /api/orders/
- POST /api/orders/
  - Body: { restaurant_id, total_amount }

## AI
- POST /api/ai/assistant
  - Body: { query }
- POST /api/ai/nutrition
  - Body: { item }
