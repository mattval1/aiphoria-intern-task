# Memory Service API
A RESTful HTTP API for managing conversation context data

## Endpoints
### Healthcheck

- `GET /healthcheck` - Service health status.

### Public data management

- `GET /v1/conversations/{convo_id}/public-data` - Retrieve public conversation data.
- `POST /v1/conversations/{convo_id}/public-data` - Update public conversation data.
- `DELETE /v1/conversations/{convo_id}/public-data` - Delete public conversation data.

### Private data management

- `GET /v1/conversations/{convo_id}/private-data` - Retrieve private conversation data.
- `POST /v1/conversations/{convo_id}/private-data` - Update private conversation data.
- `DELETE /v1/conversations/{convo_id}/private-data` - Delete private conversation data.

## Quickstart Guide
### Prerequisites
- Python
- pip
### Installation
1. Clone GitHub repository

    ` git clone https://github.com/mattval1/aiphoria-intern-task.git `
2. Create virtual environment

   `python -m venv .venv`

   `.venv\Scripts\activate` (Windows)
   
   `source .venv/bin/activate` (macOS/Linux)
3. Install dependencies

   `pip install -r requirements.txt`
4. Start server with uvicorn
   
   `uvicorn app.main:app --reload`

At this point the API should be available at http://localhost:8000.

You can use http://localhost:8000/healthcheck to check everything is running as it should be.

**Interactive documentation** is available by visiting https://localhost:8000/docs.

## Usage Example
### Store public data

`curl -X POST "http://localhost:8000/v1/conversations/conv123/public-data" -H "Content-Type: application/json" -d '{"foo":"bar","k2":{"sk3":15,"sk4":null},"k3":[1,2,3,"foo"]}'`

### Get public data

`curl -X GET "http://localhost:8000/v1/conversations/conv123/public-data"`

### Update public data

`curl -X POST "http://localhost:8000/v1/conversations/conv123/public-data" -H "Content-Type: application/json" -d '{"foo":"bar","k2":{"sk4":"val4","sk5":42},"k3":null,"k10":"val10"}'`

### Delete public data

`curl -X DELETE "http://localhost:8000/v1/conversations/conv123/public-data"`

## Testing
A test suite is available that runs comprehensive tests covering storage logic and API endpoints.

### Run all tests
`pytest`

### Run   with verbose output
`pytest -v`

### Run specific suite of tests
`pytest tests/test_memory.py`

`pytest tests/test_api.py`

## Project Structure
```
memory-service/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── data_models.py      # Pydantic data models
│   ├── storage/
│   │   ├── __init__.py
│   │   └── memory_store.py     # In-memory storage with deep merge
│   └── routers/
│       ├── __init__.py
│       └── conversation.py     # API endpoints
├── tests/
│   ├── __init__.py
│   ├── test_memory_store.py    # Storage layer tests
│   └── test_api.py             # API endpoint tests
├── requirements.txt
└── README.md
```

## Dependencies

- **FastAPI** - Framework for building APIs
- **Uvicorn** - Server for running the application
- **Pydantic** - Data validation
- **Pytest** - Testing framework
- **HTTPx** - HTTP client for testing