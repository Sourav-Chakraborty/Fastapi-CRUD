# FastAPI MongoDB Post CRUD System

A FastAPI application featuring a secure Post CRUD system with user-level isolation, MongoDB database integration, and JWT authentication. Each user can only manage (create, read, update, delete) their own posts.

## Features

- **User Authentication**: Register and Login endpoints.
- **JWT Authorization**: Secure endpoints using Bearer Tokens.
- **Post CRUD**: Complete CRUD lifecycle for user posts.
- **Ownership Isolation**: Inherent authorization checks ensuring users cannot view or modify other users' posts.
- **Database Integration**: Asynchronous MongoDB interaction using `motor`.

---

## Project Structure

```text
fastapi-crud/
├── app/
│   ├── config/
│   │   └── database.py        # MongoDB connection setup
│   ├── dependencies/
│   │   └── auth.py            # JWT authentication dependency
│   ├── models/                # Database models
│   ├── routes/
│   │   ├── auth.py            # User signup and login routes
│   │   ├── health.py          # API healthcheck route
│   │   ├── post.py            # User-isolated Post CRUD routes
│   │   ├── test_db.py         # DB connection verification route
│   │   └── user.py            # User creation route
│   ├── schemas/
│   │   ├── auth.py            # Pydantic schemas for auth
│   │   ├── post.py            # Pydantic schemas for posts
│   │   └── user.py            # Pydantic schemas for users
│   ├── utils/
│   │   ├── jwt.py             # JWT token helpers
│   │   └── password.py        # Hashing and verification utils
│   └── main.py                # FastAPI app initialization
├── .env.example               # Template for environment variables
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

---

## Prerequisites

- Python 3.10+
- MongoDB instance (Local or Atlas)

---

## Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Sourav-Chakraborty/Fastapi-CRUD.git
   cd fastapi-crud
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Unix/macOS:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Copy `.env.example` to `.env` and populate the values:
   ```bash
   MONGO_URL=mongodb://localhost:27017/fastapi_db
   SECRET_KEY=your_super_secret_jwt_key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

5. **Run the Application**:
   ```bash
   uvicorn app.main:app --reload
   ```
   The application will start at `http://127.0.0.1:8000`.

---

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login to receive a JWT access token

### User Posts (Requires Authentication Header: `Authorization: Bearer <token>`)
- `POST /posts/` - Create a new post
- `GET /posts/` - Retrieve all posts belonging to the logged-in user
- `GET /posts/{post_id}` - Retrieve a specific post (owner only)
- `PUT /posts/{post_id}` - Update a post (owner only)
- `DELETE /posts/{post_id}` - Delete a post (owner only)

### Utility / Diagnostics
- `GET /` - Root health message
- `GET /health` - Service health status check
- `GET /test-db` - Verify MongoDB connection and insertion

---

## Interactive API Docs

Once running, you can access the interactive Swagger UI documentation at:
- Swagger Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
