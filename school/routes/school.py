from django.shortcuts import get_object_or_404
from ninja import Query, Router
from school.models import Students, Room
from school.schemas import RoomSchema, RoomCreateSchema, RoomFilterSchema, Studentsschema, StudentCreateSchema

router = Router()

@router.get('salas/turmas/', response=list[Studentsschema])
def list_class(request, filters: RoomFilterSchema = Query(...)):
    turma = Students.objects.all()
    turma = filters.filter(turma)
    return turma

@router.post('alunos/add_alunos/', response=Studentsschema)
def new_studants(request, payload: StudentCreateSchema):
    room = get_object_or_404(Room, id=payload.room_id)
    student = Students.objects.create(
        name=payload.name,
        registration=payload.registration,
        room=room
    )
    return student

@router.post('salas/add_salas/', response=RoomSchema)
def new_class(request, payload: RoomCreateSchema):
    room = Room.objects.create(
        year = payload.year,
        fields = payload.fields
    )
    return room