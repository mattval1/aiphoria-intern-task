from pydantic import BaseModel, Field
from typing import Dict, Any


class DataResponse(BaseModel):
    convo_id: str = Field(..., pattern="^[a-zA-Z0-9_-]{1,50}$", description="The conversation id")
    data: Dict[str, Any] = Field(..., description="The conversation data")
