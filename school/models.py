from django.db import models

class Room(models.Model):
    year: int = models.IntegerField(null=False, blank=False)
    room: str = models.CharField(max_length=50, null=False, blank=False)

    def __str__(self):
        return f'{self.year} - {self.room}'
    
class Students(models.Model):
    name: str = models.CharField(max_length=50, null=False, blank=False)
    registration: str = models.CharField(max_length=20, unique=True, blank=False)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return self.name