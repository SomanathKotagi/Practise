from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    #return HttpResponse("Hello world , You are at chai or code")
    return render(request,'index.html')

def about(request):
    return HttpResponse("About Page")

def info(request):
    return render(request,'website/index.html')