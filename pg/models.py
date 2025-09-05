from django.db import models
from accounts.models import Profile
# Create your models here.

class Pg(models.Model):
    name = models.CharField(max_length=30)
    address = models.TextField()
    owner = models.ForeignKey(Profile,on_delete=models.CASCADE,related_name='pgs')
    amenities = models.TextField(blank=True,null=True)
    type = models.CharField(max_length=30,choices=[("Gents","Gents"),("Ladies","Ladies"),("Colive","Colive")])

    def __str__(self):
        return self.name

class Room(models.Model):
    pg = models.ForeignKey(Pg,on_delete=models.CASCADE,related_name='rooms')
    name = models.CharField(max_length=20)
    sharing = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.pg.name} - {self.name}"
    
class Bed(models.Model):
    room = models.ForeignKey(Room,on_delete=models.CASCADE,related_name='beds')
    bed_number = models.CharField(max_length=20)
    rent = models.DecimalField(max_digits=8,decimal_places=2)
    is_occupied = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.room.name} - {self.bed_number}"
    


