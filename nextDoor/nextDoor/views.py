from django.http import HttpResponse
from django.shortcuts import render

# def HomePage(request):
#     return HttpResponse("this is home page")

def HomePage(request):
    return render(request,'homePage.html')

def login(request):
    return render(request,'login.html')