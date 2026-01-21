from django.urls import path
from django.http import HttpResponse
from . import views


urlpatterns=[
    path('',views.projects, name='projects'),
    path('project/<str:i>',views.project, name='single-project'),
    path('create-project/',views.createProject,name='create-project')
]
