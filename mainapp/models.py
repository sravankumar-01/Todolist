from django.db import models

# Create your models here.
class Todolist(models.Model):
    title=models.CharField(max_length=50,blank=False)
    description=models.CharField(max_length=50,blank=True)
    completed=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    is_deleted=models.BooleanField(default=False)
    
    def __str__(self):
        return self.title

