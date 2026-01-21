from django.shortcuts import render,redirect
from django.urls import path,include
from .models import *
from .forms import ProjectForm

def projects(request):
    data=Project.objects.all()
    context={'projects':data}
    return render(request,'projects.html',context)

def project(request,i):
    data=Project.objects.get(id=i)
    context={'project':data}
    return render(request,'single-project.html',context)

def createProject(request):
    form = ProjectForm()

    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('projects')
        
    context={'form':form}
    return render(request,'create-project.html',context)

