from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>Rohith is the captain of MI</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>Hardik is the Vicecaptain of MI</h1>')
