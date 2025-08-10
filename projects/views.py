from django.shortcuts import render
from .models import Projects
# Create your views here.
def projects(request):
    porject_list = Projects.objects.all()
    context ={
        'project':porject_list
    }
    return render(request, 'projects/projects.html',context)