import logging
from fastapi import APIRouter, HTTPException, Header, Path
from typing import Optional, Dict, Any
from app.models.data_models import DataResponse
from app.storage.memory_store import MemoryStore

router = APIRouter()
store = MemoryStore()

logger = logging.getLogger("API")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
)

logger.info('API Initiated')


@router.get("/v1/conversations/{convo_id}/{scope}", responses={
    200: {"description": "Conversation data",
           "content": {
               "application/json": {
                    "example": {
                        "convo_id": "example",
                        "data": {
                            "foo": "bar",
                            "k2": {"sk3": 15, "sk4": None},
                            "k3": [1, 2, 3, "foo"]
                             }
                        }
                    }
               }
          },
    404: {"description": "Conversation data not found.",
          "content": {
              "application/json": {
                  "example": {
                      "description": "Conversation data not found."}
                  }
              }
          }
})
async def get_data(
        convo_id: str = Path(..., pattern="^[a-zA-Z0-9_-]{1,50}$", description="Conversation ID"),
        scope: str = Path(..., pattern="^(private|public)$", description="Conversation Scope"),
        aplm_correlation_id: Optional[str] = Header(None)):

    logger.info(f"GET request for {convo_id}/{scope} from {aplm_correlation_id}")

    data = store.get_data(convo_id, scope)

    if data is None:
        logger.info(f"Conversation ID not found: '{convo_id}/{scope}' - requested by {aplm_correlation_id}")
        raise HTTPException(status_code=404, detail="Conversation data not found")

    logger.info(f"GET Request successful for {convo_id}/{scope} from {aplm_correlation_id} ")

    return DataResponse(convo_id=convo_id, data=data)


@router.post("/v1/conversations/{convo_id}/{scope}", status_code=201, responses={
    201: {"description": "Updated data",
          "content": {
              "application/json": {
                  "example": {
                      "convo_id": "example_id",
                      "data": {
                          "foo": "bar",
                          "k2": {"sk3": 15, "sk4": None},
                          "k3": [1, 2, 3, "foo"]
                    }
                  }
                }
              }
          },
})
async def update_data(
        data: Dict[str, Any],
        convo_id: str = Path(..., pattern="^[a-zA-Z0-9_-]{1,50}$", description="Conversation ID"),
        scope: str = Path(..., pattern="^(private|public)$", description="Conversation Scope"),
        aplm_correlation_id: Optional[str] = Header(None)):

    logger.info(f"POST request for {convo_id}/{scope} from {aplm_correlation_id}")

    merged_data = store.update_data(convo_id, data, scope=scope)

    logger.info(f"POST request successful for {convo_id}/{scope} from {aplm_correlation_id}")

    return DataResponse(convo_id=convo_id, data=merged_data)


@router.delete("/v1/conversations/{convo_id}/{scope}", responses={
    200: {"description": "Conversation data",
           "content": {
               "application/json": {
                    "example": {
                        "message": "Successfully deleted conversation data"
                    }
               }
            }
          },
    404: {"description": "Conversation data not found.",
          "content": {
              "application/json": {
                  "example": {
                      "details": "Conversation data not found."}
              }
          }
          }
})
async def delete_data(
        convo_id: str = Path(..., pattern="^[a-zA-Z0-9_-]{1,50}$", description="Conversation ID"),
        scope: str = Path(..., pattern="^(private|public)$", description="Conversation scope"),
        aplm_correlation_id: Optional[str] = Header(None)):

    logger.info(f"DELETE request for {convo_id}/{scope} from {aplm_correlation_id}")

    delete = store.delete_data(convo_id, scope)

    if not delete:
        logger.info(f"Conversation ID not found: {convo_id}/{scope} - requested by {aplm_correlation_id}")
        raise HTTPException(status_code=404, detail="Conversation data not found")

    logger.info(f"DELETE request successful for {convo_id}/{scope} from {aplm_correlation_id}")

    return {"message": "Conversation data deleted"}