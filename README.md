################
FastAPI Todo App
################

A simple FastAPI application with CRUD functionality, Alembic migrations, background tasks (email notifications), JWT authentication, and Docker support.

#####Features######

CRUD operations for Users and Todos

Related tables: User and Todo

Pydantic models for request/response validation

JWT-based authentication

Background task: sends email notifications on todo creation

Alembic migrations for database management

Dockerized for easy setup

#####Requirements#####

Python 3.13+

Docker (optional, for containerized setup)

SQLite (default database, configurable via .env)


#######Setup Instructions#########
1. Clone the repository
git clone <your-github-repo-url>
cd FAST-API

2. Create virtual environment
python -m venv myvenv
source myvenv/bin/activate  # On Windows: myvenv\Scripts\activate

3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

4. Configure environment variables

Create a .env file in the app/core/ directory (already included):

DATABASE_URL=sqlite:///./dev.db
SECRET_KEY=replace-with-a-secret
ACCESS_TOKEN_EXPIRE_MINUTES=30
ALGORITHM=HS256
APP_NAME=FastAPI Todo App

5. Run Alembic migrations
# Initialize database tables
alembic upgrade head


Cross-machine tip: The alembic.ini file and migration scripts are included, so anyone can clone the repo and run alembic upgrade head to get the same database schema.

6. Run the FastAPI server
uvicorn app.main:app --reload


Open http://127.0.0.1:8000/docs
 to view the Swagger UI and test endpoints.

7. Example curl requests
Create a user
curl -X POST "http://127.0.0.1:8000/users/" -H "Content-Type: application/json" -d '{"email": "test@example.com", "password": "password123"}'

Login to get JWT token
curl -X POST "http://127.0.0.1:8000/auth/login" -H "Content-Type: application/x-www-form-urlencoded" -d "username=test@example.com&password=password123"

Create a todo (replace <TOKEN> with JWT)
curl -X POST "http://127.0.0.1:8000/todos/" -H "Authorization: Bearer <TOKEN>" -H "Content-Type: application/json" -d '{"title": "Finish assessment", "description": "Complete all tasks"}'

Get all todos
curl -X GET "http://127.0.0.1:8000/todos/" -H "Authorization: Bearer <TOKEN>"

Update a todo
curl -X PUT "http://127.0.0.1:8000/todos/1" -H "Authorization: Bearer <TOKEN>" -H "Content-Type: application/json" -d '{"title": "Updated Todo", "description": "Updated description"}'

Delete a todo
curl -X DELETE "http://127.0.0.1:8000/todos/1" -H "Authorization: Bearer <TOKEN>"


Background tasks (email notifications) will print messages in the console when creating todos.

8. Docker Setup (Optional)
docker build -t fastapi-todo-app .
docker run -d -p 8000:8000 fastapi-todo-app


Access the app at http://127.0.0.1:8000/docs

9. Notes

The SQLite database file is dev.db.

JWT tokens are required for protected endpoints.

Background tasks do not block the main API operations.