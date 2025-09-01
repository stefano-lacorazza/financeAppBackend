# Finance Tracker API Documentation

## Categories

### List All Categories
- `GET /api/categories/`
- **Response:**
  ```json
  [
    { "id": 1, "name": "Salary" },
    { "id": 2, "name": "Groceries" }
  ]
  ```

### Create Category
- `POST /api/categories/`
- **Request Body:**
  ```json
  { "name": "Salary" }
  ```
- **Response:**
  ```json
  { "id": 1, "name": "Salary" }
  ```

### Retrieve Category
- `GET /api/categories/<id>/`
- **Response:**
  ```json
  { "id": 1, "name": "Salary" }
  ```

### Update Category
- `PUT /api/categories/<id>/`
- **Request Body:**
  ```json
  { "name": "Bonus" }
  ```
- **Response:**
  ```json
  { "id": 1, "name": "Bonus" }
  ```

### Delete Category
- `DELETE /api/categories/<id>/`
- **Response:**
  Status 204 No Content

---

## Incomes

### List All Incomes By User
- `GET /api/incomes-by-user/<user_id>/`
- **Response:**
  ```json
  [
    {
      "id": 1,
      "amount": "2500.00",
      "category": 1,
      "date": "2025-08-29",
      "description": "August salary",
      "user": 1
    }
  ]
  ```

### List All Incomes
- `GET /api/incomes/`
- **Response:**
  ```json
  [
    {
      "id": 1,
      "amount": "2500.00",
      "category": 1,
      "date": "2025-08-29",
      "description": "August salary",
      "user": 1
    }
  ]
  ```

### Create Income
- `POST /api/incomes/`
- **Request Body:**
  ```json
  {
    "amount": 2500.00,
    "category": 1,
    "date": "2025-08-29",
    "description": "August salary",
    "user": 1
  }
  ```
- **Response:**
  ```json
  {
    "id": 1,
    "amount": "2500.00",
    "category": 1,
    "date": "2025-08-29",
    "description": "August salary",
    "user": 1
  }
  ```

### Retrieve Income
- `GET /api/incomes/<id>/`
- **Response:**
  ```json
  {
    "id": 1,
    "amount": "2500.00",
    "category": 1,
    "date": "2025-08-29",
    "description": "August salary",
    "user": 1
  }
  ```

### Update Income
- `PUT /api/incomes/<id>/`
- **Request Body:**
  ```json
  {
    "amount": 2600.00,
    "category": 1,
    "date": "2025-08-29",
    "description": "Updated salary",
    "user": 1
  }
  ```
- **Response:**
  ```json
  {
    "id": 1,
    "amount": "2600.00",
    "category": 1,
    "date": "2025-08-29",
    "description": "Updated salary",
    "user": 1
  }
  ```

### Delete Income
- `DELETE /api/incomes/<id>/`
- **Response:**
  Status 204 No Content

---

## Expenses

### List All Expenses By User
- `GET /api/expenses-by-user/<user_id>/`
- **Response:**
  ```json
  [
    {
      "id": 1,
      "amount": "100.00",
      "category": 2,
      "date": "2025-08-29",
      "description": "Groceries",
      "user": 1,
      "transaction_type": "debit"
    }
  ]
  ```

### List All Expenses
- `GET /api/expenses/`
- **Response:**
  ```json
  [
    {
      "id": 1,
      "amount": "100.00",
      "category": 2,
      "date": "2025-08-29",
      "description": "Groceries",
      "user": 1,
      "transaction_type": "debit"
    }
  ]
  ```

### Create Expense
- `POST /api/expenses/`
- **Request Body:**
  ```json
  {
    "amount": 100.00,
    "category": 2,
    "date": "2025-08-29",
    "description": "Groceries",
    "user": 1,
    "transaction_type": "debit"
  }
  ```
- **Response:**
  ```json
  {
    "id": 1,
    "amount": "100.00",
    "category": 2,
    "date": "2025-08-29",
    "description": "Groceries",
    "user": 1,
    "transaction_type": "debit"
  }
  ```

### Retrieve Expense
- `GET /api/expenses/<id>/`
- **Response:**
  ```json
  {
    "id": 1,
    "amount": "100.00",
    "category": 2,
    "date": "2025-08-29",
    "description": "Groceries",
    "user": 1,
    "transaction_type": "debit"
  }
  ```

### Update Expense
- `PUT /api/expenses/<id>/`
- **Request Body:**
  ```json
  {
    "amount": 120.00,
    "category": 2,
    "date": "2025-08-29",
    "description": "Groceries updated",
    "user": 1,
    "transaction_type": "debit"
  }
  ```
- **Response:**
  ```json
  {
    "id": 1,
    "amount": "120.00",
    "category": 2,
    "date": "2025-08-29",
    "description": "Groceries updated",
    "user": 1,
    "transaction_type": "debit"
  }
  ```

### Delete Expense
- `DELETE /api/expenses/<id>/`
- **Response:**
  Status 204 No Content

---

## Budgets

### List All Budgets
- `GET /api/budgets/`
- **Response:**
  ```json
  [
    {
      "id": 1,
      "category": 2,
      "limit": "500.00"
    }
  ]
  ```

### Create Budget
- `POST /api/budgets/`
- **Request Body:**
  ```json
  {
    "category": 2,
    "limit": 500.00
  }
  ```
- **Response:**
  ```json
  {
    "id": 1,
    "category": 2,
    "limit": "500.00"
  }
  ```

### Retrieve Budget
- `GET /api/budgets/<id>/`
- **Response:**
  ```json
  {
    "id": 1,
    "category": 2,
    "limit": "500.00"
  }
  ```

### Update Budget
- `PUT /api/budgets/<id>/`
- **Request Body:**
  ```json
  {
    "category": 2,
    "limit": 600.00
  }
  ```
- **Response:**
  ```json
  {
    "id": 1,
    "category": 2,
    "limit": "600.00"
  }
  ```

### Delete Budget
- `DELETE /api/budgets/<id>/`
- **Response:**
  Status 204 No Content

---

## Account & Analytics Endpoints

### Get Account Balance
- `GET /api/account-balance/<user_id>/`
- **Response:**
  ```json
  {
    "user_id": 1,
    "balance": "2500.00"
  }
  ```

### Get Monthly Summary
- `GET /api/monthly-summary/<user_id>/`
- **Response:**
  ```json
  {
    "user_id": 1,
    "month": "2025-08",
    "total_income": "2500.00",
    "total_debit_expense": "100.00",
    "total_credit_expense": "0.00",
    "account_balance": "2400.00"
  }
  ```

### Get Total Expenses by Category (for a user)
- `GET /api/total-expenses-by-category/<user_id>/`
- **Response:**
  ```json
  [
    { "category": "Groceries", "total_expense": "100.00" },
    { "category": "Transport", "total_expense": "50.00" }
  ]
  ```

---

**Usage Notes:**
- For GET requests, no body is required.
- For POST/PUT/PATCH, use the example request bodies above.
- All responses are in JSON format.
- IDs for `category` and `user` must exist in the database.
