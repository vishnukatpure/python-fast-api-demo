# FastAPI MySQL CRUD API

A simple REST API built with **FastAPI**, **SQLAlchemy**, and **MySQL** for managing products.

This project demonstrates a clean backend structure with:

* FastAPI for API development
* SQLAlchemy ORM for database operations
* MySQL as the database
* Pydantic for request/response validation
* Layered architecture (Resource → Service → Model)

---

# 🚀 Features

* Create Product
* Get All Products
* Get Product By ID
* Update Product
* Delete Product
* MySQL database integration
* Automatic API documentation (Swagger UI)
* CORS enabled

---

# 🛠 Tech Stack

* Python 3.11+
* FastAPI
* SQLAlchemy
* Pydantic
* MySQL
* Uvicorn

---

# 📂 Project Structure

```
python-fast-api-crud
│
├── main.py
├── DatabaseConfig.py
│
├── models
│   └── Product.py
│   └── CustomerInformation.py
│
├── services
│   └── ProductService.py
│   └── CustomerService.py
│
├── routers
│   └── CustomerResouce.py
│   └── ProductResource.py
│
└── requirements.txt
```

---

# ⚙️ Installation

### 1. Clone Repository

```
git clone https://github.com/yourusername/python-fast-api-crud.git
cd python-fast-api-crud
```

---

### 2. Create Virtual Environment

```
python -m venv fast-api-env
```

Activate environment:

Windows

```
fast-api-env\Scripts\activate.bat
```

Linux / Mac

```
source fast-api-env/bin/activate
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

# 🗄 Database Configuration

Update **DatabaseConfig.py**

Example:

```
DATABASE_URL = "mysql+mysqlconnector://username:password@localhost:3307/python_test"
```

---

# ▶️ Run the Application

```
uvicorn main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

# 📚 API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# 📡 API Endpoints

### Get All Products

```
GET /products
```

---

### Get Product by ID

```
GET /products/{id}
```

---

### Create Product

```
POST /products
```

Example request body:

```
{
  "name": "Laptop",
  "description": "Gaming Laptop",
  "price": 75000,
  "quantity": 10
}
```

---

### Update Product

```
PUT /products/{id}
```

---

### Delete Product

```
DELETE /products/{id}
```

---

# 🧩 Example Product Table

| id | name   | description    | price | quantity |
| -- | ------ | -------------- | ----- | -------- |
| 1  | Laptop | Gaming Laptop  | 75000 | 10       |
| 2  | Mouse  | Wireless Mouse | 500   | 50       |

---

# 🧪 Testing API

You can test APIs using:

* Swagger UI
* Postman
* curl

---

# 🔐 CORS Configuration

CORS is enabled to allow frontend apps (React, Angular, etc.) to access the API.

```
allow_origins=["*"]
```

For production, restrict origins.

---


