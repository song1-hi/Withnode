from django.db import models
from clubs.models import Clublist

class CrewApplication(models.Model):
    crew = models.ForeignKey(Clublist, on_delete=models.CASCADE, related_name='applications')
    name = models.CharField(max_length=50)
    contact = models.CharField(max_length=100)
    motivation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} → {self.crew.title}"