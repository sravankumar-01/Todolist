# from django.shortcuts import render
from .models import Todolist

from mainapp.serializers import sources
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status 




@api_view(['GET','PUT','DELETE','POST'])
def tasks(request,id=None):
   
    try:
        if id:
            tasks=Todolist.objects.get(id=id)
        else:
            tasks=Todolist.objects.filter(is_deleted=False)
    except Todolist.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)


    if request.method=="GET":
        if id:        
           context=sources(tasks)
        else: 
            context=sources(tasks,many=True)    
        return Response(context.data)
    
    if request.method=="POST" and not id:       
        context=sources(data=request.data)
        if context.is_valid():
            context.save()
            return Response(context.data,status=status.HTTP_201_CREATED) 
        return Response(context.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method=='PUT':
        context=sources(tasks,data=request.data)
        if context.is_valid():
            context.save()
            return Response(context.data)
        return Response(context.errors)
    
    if request.method=='DELETE':
        tasks.is_deleted=True
        tasks.save()
        
        return Response(status=status.HTTP_204_NO_CONTENT)








