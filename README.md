# Personal Finance Tracker API

A beginner-friendly REST API project built with FastAPI.

## What This Project Does

- User registration and login with JWT authentication
- CRUD for income and expense transactions
- Categories for transactions (Food, Rent, Salary, Transport, Utilities)
- Monthly summary endpoint (income vs expenses)
- Budget tracking with alert endpoint

## Tech Stack

- FastAPI
- SQLite
- SQLAlchemy ORM
- Pydantic
- JWT (python-jose)
- pytest
- Docker

## Project Structure

```
finance-tracker/
	app/
		api/routes/
		core/
		db/
		schemas/
		services/
		main.py
		config.py
	tests/
	.env
	.env.example
	Dockerfile
	docker-compose.yml
	requirements.txt
```

## Step 1: Install Dependencies

Use Python 3.14 in this workspace.

```powershell
cd "c:\personal finance tracker\Finance_tracker"
C:/Users/Shabutha/AppData/Local/Python/pythoncore-3.14-64/python.exe -m pip install -r requirements.txt
```

## Step 2: Configure Environment

Copy the environment template and update values if needed.

```powershell
Copy-Item .env.example .env -Force
```

## Step 3: Run the API

```powershell
cd "c:\personal finance tracker\Finance_tracker"
C:/Users/Shabutha/AppData/Local/Python/pythoncore-3.14-64/python.exe -m uvicorn app.main:app --reload
```

Open:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/health

## Step 4: Run Tests

```powershell
cd "c:\personal finance tracker\Finance_tracker"
C:/Users/Shabutha/AppData/Local/Python/pythoncore-3.14-64/python.exe -m pytest -q
```

## Main Endpoints

- POST /auth/register
- POST /auth/login
- GET /categories
- POST /categories
- PUT /categories/{category_id}
- DELETE /categories/{category_id}
- POST /transactions
- GET /transactions
- GET /transactions/{transaction_id}
- PUT /transactions/{transaction_id}
- DELETE /transactions/{transaction_id}
- GET /summary/{month}
- GET /summary/{month}/alerts
- POST /summary/budgets
- GET /summary/budgets/{month}
- PUT /summary/budgets/{budget_id}
- DELETE /summary/budgets/{budget_id}

## Common Beginner Mistakes

- Forgetting Authorization header for protected endpoints
- Using invalid month format (must be YYYY-MM)
- Sending amount as negative number (amount must be greater than 0)
- Forgetting to run tests after code changes

## What to Google If Stuck

- FastAPI Depends example
- SQLAlchemy SessionLocal pattern
- JWT authentication FastAPI python-jose
- FastAPI TestClient pytest examples
- Docker run FastAPI app
