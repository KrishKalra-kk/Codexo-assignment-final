# Banking REST API

A simple in-memory REST API for managing bank accounts, built with FastAPI.

## Overview

The app lets you create bank accounts, deposit and withdraw money, transfer
between accounts, and look up account details. All data lives in memory for
the duration of the process — nothing is persisted to a database.

## Tech Stack

- Python 3.11+
- FastAPI
- Uvicorn (ASGI server)
- Pydantic (request/response validation)
- Pytest + httpx (tests)

## Prerequisites

- Python 3.11 or newer
- pip

## Setup & Run

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.
Interactive Swagger docs: `http://127.0.0.1:8000/docs`

## Running Tests

```bash
pytest -v
```

## Project Structure

```
app/
  models.py     -> Account: OOP domain class, encapsulates balance & rules
  service.py    -> AccountService: all business logic, in-memory store
  schemas.py    -> Pydantic request/response models
  exceptions.py -> Custom exceptions (NotFound, AlreadyExists, InvalidTransaction)
  routes.py     -> API routes (controller layer) - thin, delegates to service
  main.py       -> FastAPI app setup, mounts the router
test_api.py     -> API-level test cases (pytest + FastAPI TestClient)
```

Business logic never lives in the route functions — routes only translate
between HTTP and the `AccountService`, and translate service exceptions into
the right HTTP status codes.

## Implemented APIs

| Method | Endpoint                              | Description                          |
|--------|----------------------------------------|---------------------------------------|
| POST   | `/accounts`                           | Create a new account                  |
| GET    | `/accounts`                           | List all accounts                     |
| GET    | `/accounts/{account_number}`          | Get one account's details             |
| POST   | `/accounts/{account_number}/deposit`  | Deposit money                         |
| POST   | `/accounts/{account_number}/withdraw` | Withdraw money                        |
| POST   | `/accounts/{account_number}/transfer` | Transfer money to another account (bonus) |
| DELETE | `/accounts/{account_number}`          | Delete an account (bonus)             |

### Sample: Create Account

```bash
curl -X POST http://127.0.0.1:8000/accounts \
  -H "Content-Type: application/json" \
  -d '{"account_number":"ACC101","account_holder_name":"Rahul Sharma","initial_balance":5000}'
```

### Sample: Deposit

```bash
curl -X POST http://127.0.0.1:8000/accounts/ACC101/deposit \
  -H "Content-Type: application/json" \
  -d '{"amount":1000}'
```
