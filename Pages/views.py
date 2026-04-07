from django.shortcuts import render
from django.http import HttpResponse

def about(Request):
    return HttpResponse("About us: this is our first view of app pages")
# Create your views here.
