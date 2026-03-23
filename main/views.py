from django.shortcuts import render,redirect
from . import models
# Create your views here.
def home(request):
    todos=models.Todo.objects.all()
    return render(request,'main.html',{"todos":todos})
def addtodo(request):
    title=(request.POST.get('title'))
    models.Todo.objects.create(title=title)
    return redirect('home')
def donetodo(request,id):
    todo = models.Todo.objects.get(id=id)
    todo.done=True
    todo.save()
    return redirect('home')
def del_todo(request,id):
    todo = models.Todo.objects.get(id=id)
    todo.delete()
    return redirect('home')