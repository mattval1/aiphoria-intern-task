from pydantic import BaseModel
from typing import Dict, Any

class DataRequest(BaseModel):
    data: Dict[str, Any]

class DataResponse(BaseModel):
    conversation_id: str
    data: Dict[str, Any]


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