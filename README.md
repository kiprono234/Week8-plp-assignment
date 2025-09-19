FastAPI CRUD App 🚀

A simple CRUD (Create, Read, Update, Delete) application built with FastAPI and SQLAlchemy.
This project demonstrates how to build clean, testable APIs with request/response validation using Pydantic schemas.

📌 Features

RESTful API using FastAPI

Database models with SQLAlchemy

Request/Response validation with Pydantic

CRUD operations for:

Products

Orders

Interactive API docs (Swagger UI & ReDoc) included out-of-the-box

⚙️ Tech Stack

Python 3.10+

FastAPI

SQLAlchemy

SQLite (default, can be swapped with Postgres/MySQL)

Uvicorn (ASGI server)

📂 Project Structure
fastapi-crud-app/
│── main.py            # FastAPI app & routes
│── models.py          # SQLAlchemy models
│── schemas.py         # Pydantic schemas
│── crud.py            # CRUD helper functions
│── database.py        # Database session & engine
│── requirements.txt   # Python dependencies
│── README.md          # Project documentation

🚀 Getting Started
1. Clone the repo
git clone https://github.com/<your-username>/fastapi-crud-app.git
cd fastapi-crud-app

2. Create a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the app
uvicorn main:app --reload

5. Open in browser

Swagger UI → http://127.0.0.1:8000/docs

ReDoc → http://127.0.0.1:8000/redoc

Root welcome page → http://127.0.0.1:8000/

📖 API Endpoints
Products
Method	Endpoint	Description
POST	/products/	Create a new product
GET	/products/	Get all products
GET	/products/{id}	Get product by ID
PUT	/products/{id}	Update a product
DELETE	/products/{id}	Delete a product
Orders
Method	Endpoint	Description
POST	/orders/	Create a new order
GET	/orders/	Get all orders
🧪 Example Requests
Create Product
curl -X POST "http://127.0.0.1:8000/products/" \
-H "Content-Type: application/json" \
-d '{"name": "Laptop", "price": 999.99}'

Get All Products
curl -X GET "http://127.0.0.1:8000/products/"

📘 API Documentation

FastAPI automatically generates interactive API docs:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

📝 License

This project is licensed under the MIT License.# Week8-plp-assignment
