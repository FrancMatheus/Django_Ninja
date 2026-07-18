from dataclasses import dataclass, field

@dataclass
class RoomEntity:
    id: int | None = field(default= None)
    year: int = field(default= 1)
    room: str = field(default= '')
    
    def swich_year(self, new_year: int) -> None:
        if not new_year:...
        self.year = new_year

    def swich_room(self, new_room: int) ->None:
        if not new_room:...
        self.room = new_room

@dataclass
class StudantsEntity:
    id: int | None = field(default= None)
    name: str = field(default= '')
    registration: str = field(default= None)
    room: int | None = field(default= None)

    def swich_name(self, new_name: str) -> None:
        if not new_name:...
        self.name = new_name

    def swich_registration(self, new_registration: str) -> None:
        if not new_registration:...
        self.registration = new_registration
