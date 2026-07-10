from django.db import models

class Room(models.Model):
    year: int = models.IntegerField(null=False, blank=False)
    room: str = models.CharField(max_length=50, null=False, blank=False)

    def __str__(self):
        return f'{self.year} - {self.room}'
    
class Turma(models.Model):
    name: str = models.CharField(max_length=50, null=False, blank=False)
    registracion = models.CharField(max_length=20, unique=True, blank=False)
    id = models.ForeignKey(Room,  primary_key=True, on_delete=models.PROTECT, related_name='students')

    def __str__(self):
        return self.name