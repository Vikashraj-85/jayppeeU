from django.shortcuts import render,redirect

# Create your views here.
from django.http import HttpResponse,JsonResponse,HttpResponseRedirect
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer
from .forms import userform
from django.core.paginator import Paginator
#  to show what request contain inside
def req(request):
    if request.method=="GET":
        return HttpResponse("this is get")

# test
def test(request):
    return HttpResponse("this is working!!!")

# 🔹 CREATE + READ ALL
@api_view(['GET', 'POST'])
def student_list(request):

    # READ
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    # CREATE
    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


# 🔹 READ ONE + UPDATE + DELETE
@api_view(['GET', 'PUT', 'DELETE'])
def student_detail(request, id):

    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'})

    # READ ONE
    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    # UPDATE
    if request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    # DELETE
    if request.method == 'DELETE':
        student.delete()
        return Response({'message': 'Deleted successfully'})

def home(request):
    return HttpResponse("hii this is home page")

def home1(request):
    return render(request,'index.html')

def show(request):
    data={
        "titile":"titanic",
        "des":"hii this is data",
        "course":['php','java','c','c++'],
        "numbers":[1,2,3,4,5],
    }
    return render(request,'shows.html',data)

def static(request):
    return render(request,'static.html')

def extend1(request):
    return render(request,'extend1.html')

def extend2(request):
    return render(request,'extend2.html')

def userForm(request):
    fn=userform()
    data={
        'form':fn
    }
    try:
        if request.method == 'POST' :
            # n1=request.GET['username']
            # n1=request.GET['username']
            # n3=request.GET['userpass']
             return #  f@gmail.com
        else :
            n1=request.GET['username']
            n1=request.GET['username']
            n3=request.GET['userpass']
            print(n1,n2,n3)
            # return redirect('/api/extend1/')

    except:
        pass
    return render(request,'userForm.html',data)

def submitform(request):
    return render(request,'submitform.html')

from api.models import Student
def showData(request):
    student_data= Student.objects.all()
    # adding paginator here
    paginator=Paginator(student_data,1)
    page_num=request.GET.get('page')
    final_student_data=paginator.get_page(page_num)
    # ending and send our fainal dat to the html page
    if request.method == 'GET':
        str=request.GET.get('username')
        if str != None:
            final_student_data=Student.objects.filter(name=str)        # ----->it search with full name
            # student_data=Student.objects.filter(name__icontains=str) #----> it will search with only some character of any data 

    data={
        'sd':final_student_data,
    }
    return render(request, 'show_data.html',data)

def showSData(request,slug):
    student_data= Student.objects.get(new_slug=slug)
    data={
        's':student_data
    }

    return render(request,'student_data.html' ,data)
