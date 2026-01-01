from django.db import models

# Create your models here.

class Activites(models.Model):
    Task = models.CharField(max_length=100)
    is_completed = models.BooleanField(default=False)
    Created_at = models.DateField(auto_now_add=True)
    Updated_at = models.DateField(auto_now=True)

    def __str__(self):
        return self.Task