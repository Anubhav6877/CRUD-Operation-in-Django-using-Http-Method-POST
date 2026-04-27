
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template import loader
from WebApplication1.models import Student

def InsertStudents(request):
    rollno=request.POST['num1']
    name=request.POST['num2']
    age=request.POST['num3']
    section=request.POST['num4']
    sem=request.POST['num5']

    S=Student(rollno=rollno,name=name,age=age,section=section,sem=sem)
    S.save()
    return redirect('./View-Students')

def ViewStudents(request):
    s1=Student.objects.all().values()
    return render(request,'view-students.html',{'S1':s1})

def NewStudents(request):
    return render(request,'new-students.html')
