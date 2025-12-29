# models.py
from django.db import models

class APIScript(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.TextField()  # Python logic
    active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    