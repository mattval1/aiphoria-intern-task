from pydantic import BaseModel, Field
from typing import Dict, Any



class DataResponse(BaseModel):
    convo_id: str = Field(..., pattern="^[a-zA-Z0-9_-]{1,50}$", description="The conversation id")
    data: Dict[str, Any] = Field(..., description="The conversation data")


'''
# Temporary test
if __name__ == "__main__":
    # Test valid data
    test_data = DataRequest(data={"name": "John", "age": 25})
    print("Valid Data:", test_data.data)

    # Invalid data
    try:
        bad_data = DataRequest(wrong_field="value")
    except Exception as e:
        print("Error: ", e)
'''