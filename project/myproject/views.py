from django.http import HttpResponse
from django.shortcuts import render
from myproject.models import *
# Create your views here.

def Registeration(requet):
    return  render(requet, 'Untitled-16.html')

def Registeration_post(request):
    first=request.POST['textfield']
    age=request.POST['textfield2']
    email=request.POST['textfield3']
    phone=request.POST['textfield4']
    sex=request.POST['RadioGroup1']
    ob=boys()
    ob.fname=first
    ob.age=age
    ob.email=email
    ob.phone=phone
    ob.sex=sex
    ob.save()
    return HttpResponse("ok")
