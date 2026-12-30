
# Multi-List Todo System

## Project Description
A Flask-based Multi-List Todo System that allows users to create multiple todo lists and manage tasks inside each list.

## Features
- Create multiple todo lists
- View all todo lists
- Add items to a list
- Mark items as completed
- Delete items
- Delete todo lists
- Track completed and total items
- REST API support

## Technologies Used
- Python
- Flask
- HTML
- CSS
- SQLite
- SQLAlchemy
- Postman

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/lists | Get all lists |
| POST | /api/lists | Create a new list |
| GET | /api/lists/{list_id} | Get a single list |
| PUT | /api/lists/{list_id} | Update a list |
| DELETE | /api/lists/{list_id} | Delete a list |
| POST | /api/lists/{list_id}/items | Add an item |
| PUT | /api/items/{item_id} | Toggle item status |
| DELETE | /api/items/{item_id} | Delete an item |

## How to Run the Project

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the required packages.
4. Run the Flask application.

```bash
pip install flask flask-sqlalchemy
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000/

## API Testing
API endpoints are tested using Postman.

Postman collection: `Multi-List_Todo_API.postman_collection.json`
