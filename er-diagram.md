# ER Diagram

```mermaid
erDiagram
  USERS ||--o{ RESTAURANTS : owns
  USERS ||--o{ ORDERS : places
  RESTAURANTS ||--o{ FOOD_ITEMS : serves
  RESTAURANTS ||--o{ ORDERS : receives

  USERS {
    int id PK
    string email
    string full_name
    string hashed_password
    string role
    bool is_verified
  }

  RESTAURANTS {
    int id PK
    string name
    string cuisine
    float rating
    int owner_id FK
  }

  FOOD_ITEMS {
    int id PK
    string name
    float price
    int calories
    float protein
    float carbs
    float fat
    float sugar
    int restaurant_id FK
  }

  ORDERS {
    int id PK
    int user_id FK
    int restaurant_id FK
    float total_amount
    string status
  }
```
