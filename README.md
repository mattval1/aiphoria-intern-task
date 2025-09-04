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
- Python 3.13
- pip
### Installation
1. Clone GitHub repository

    ` git clone URL `
2. Create virtual environment

   `python -m venv venv`

   `venv\Scripts\activate` (Windows)
   
   `source venv/bin/activate` (macOS/Linux)
3. Install dependencies

   `pip install -r requirments.txt`
4. Start server with uvicorn
   
   `uvicorn app.main:app --reload`

At this point the API should be available at http://localhost:8000.

You can use http://localhost:8000/healthcheck to check everything is running as it should be.

**Interactive documentation** is available by visiting https://localhost:8000/docs.

## Usage Example
### Store public data

`curl -X POST "http://localhost:8000/v1/conversations/conv123/public-data" \
  -H "Content-Type: application/json" \
  -d '{
	"foo":"bar",
	"k2": {
		"sk3":15,
		"sk4": null
	},
	"k3": [1,2,3,"foo"]
}'`

### Get public data

`curl -X GET "http://localhost:8000/v1/conversations/conv123/public-data"`

### Update public data

`curl -X POST "http://localhost:8000/v1/conversations/conv123/public-data" \
  -H "Content-Type: application/json" \
  -d '{
	"k2": {
		"sk4": "val4",
		"sk5": 42
	},
	"k3": null,
	"k10": "val10"
}'`