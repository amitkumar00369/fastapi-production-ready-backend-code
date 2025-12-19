from pydantic import BaseModel

class mlRequiredFields(BaseModel):
    lat: float
    lon: float
    type: str
    price: int
    year: int
    month: int
    day: int
    window: int
    city: str
    room: str
class requiredPredictFields(BaseModel):
    year: int
    type: str