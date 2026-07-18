from typing import Optional, Annotated
from ninja import ModelSchema, FilterSchema, Schema, Field, FilterLookup
from .models import Room, Students
from django.db.models import Q


class RoomSchema(ModelSchema):
    class Meta:
        model = Room
        fields = ('year', 'room')

class RoomInSchema(Schema):
    year: int
    fields: str

class RoomFilterSchema(FilterSchema):
    name: Annotated[Optional[str], FilterLookup("name__icontains")] = None
    room_id: Optional[str] = Field(None, q='room_id')
    room_name: Optional[str] = Field(None, q='room_name__icontains')

    room_filter: Optional[int] = None

    def filter_room_filter(self, value: int) -> Q:
        if value is None:
            return Q()
        return Q(room_id=value)

class Studentsschema(ModelSchema):
    class Meta:
        model = Students
        fields = ('id', 'name', 'registration', 'room')

class StudentInSchema(Schema):
    name: str
    registration: str
    room_id: int