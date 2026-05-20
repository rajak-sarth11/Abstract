from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("HI sarth this side")
# Create your views here.
