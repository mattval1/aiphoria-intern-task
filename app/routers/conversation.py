from fastapi import APIRouter, HTTPException, Header
from typing import Optional
from app.models.data_models import DataRequest, DataResponse
from app.storage.memory_store import MemoryStore

router = APIRouter()
store = MemoryStore()

# Public data management
@router.get("/v1/conversations/{conversation_id}/public-data")
async def get_public_data(convo_id: str, aplm_correlation_id: Optional[str] = Header(None)):
    data = store.get_public_data(convo_id)

    if data is None:
        raise HTTPException(status_code=404, detail="Conversation data not found")

    return DataResponse(convo_id=convo_id, data=data)

@router.post("/v1/conversations/{conversation_id}/public-data")
async def update_public_data(convo_id: str, data: DataRequest, aplm_correlation_id: Optional[str] = Header(None)):
    merged_data = store.update_public_data(convo_id, data.data)

    return DataResponse(convo_id=convo_id, data=merged_data)

@router.delete("/v1/conversations/{conversation_id}/public-data")
async def delete_public_data(convo_id: str, aplm_correlation_id: Optional[str] = Header(None)):
    delete = store.delete_public_data(convo_id)

    if not delete:
        raise HTTPException(status_code=404, detail="Conversation data not found")

    return {"message": "Conversation data deleted"}

#Private data management
@router.get("/v1/conversations/{conversation_id}/private-data")
async def get_private_data(convo_id: str, aplm_correlation_id: Optional[str] = Header(None)):
    data = store.get_private_data(convo_id)

    if data is None:
        raise HTTPException(status_code=404, detail="Conversation data not found")

    return DataResponse(convo_id=convo_id, data=data)

@router.post("/v1/conversations/{conversation_id}/private-data")
async def update_private_data(convo_id: str, data: DataRequest, aplm_correlation_id: Optional[str] = Header(None)):
    merged_data = store.update_private_data(convo_id, data.data)

    return DataResponse(convo_id=convo_id, data=merged_data)

@router.delete("/v1/conversations/{conversation_id}/private-data")
async def delete_private_data(convo_id: str, aplm_correlation_id: Optional[str] = Header(None)):
    delete = store.delete_private_data(convo_id)

    if not delete:
        raise HTTPException(status_code=404, detail="Conversation data not found")

    return {"message": "Conversation data deleted"}
