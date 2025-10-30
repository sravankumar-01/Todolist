from .models import Todolist 
from rest_framework import serializers 

class sources(serializers.ModelSerializer):
    class Meta:
        model= Todolist
        fields="__all__"