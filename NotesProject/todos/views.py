from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def hello_world_view(request):
    return HttpResponse("Hello World")


def hello_python(request):
    return HttpResponse("Hello Python")

def welcome(request):
    return render(request, 'todos/welcome.html')