from pydantic import BaseModel

class RoomInDTO(BaseModel):
    year: str
    fields: str

class StudentInDTO(BaseModel):
    name: str
    registration: str
    room_id: int
