from django.db import models
class Recipe(models.Model):
    ingredients=models.TextField()
    minutes=models.PositiveIntegerField(default=30)
    recipe=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
