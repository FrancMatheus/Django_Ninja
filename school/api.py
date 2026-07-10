from ninja import NinjaAPI
from .models import Turma, Room

api = NinjaAPI()

@api.get('/salas/alunos')
def list_class(request):
    return Turma.objects.all()

@api.post('/salas/nova_sala')
def new_class(request):
    ...