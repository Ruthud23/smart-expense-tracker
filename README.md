# Smart Expense Tracker API

## Project Description
This is a simple REST API built using FastAPI to manage personal expenses.

## Features
- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense

## Technologies Used
- Python
- FastAPI
- Pytest

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
py -m uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
py -m pytest
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Home |
| POST | /expenses | Add Expense |
| GET | /expenses | View All Expenses |
| GET | /expenses?category=Food | Filter Expenses |
| GET | /expenses/total | Calculate Total Expenses |
| GET | /expenses/total/{category} | Calculate Total by Category |
| DELETE | /expenses/{expense_id} | Delete Expense |