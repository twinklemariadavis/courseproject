from django.shortcuts import render,redirect
from django.contrib import messages
from courseapp.models import Courses,Student
# Create your views here.
def home(request):
    return render(request,'home.html')
def course(request):
    return render(request,'course.html')    
def add_course(request):
    if(request.method=='POST'):
        cname=request.POST['cname']
        cprice=request.POST['cprice']
        cd=Courses(cname=cname,cprice=cprice)
        cd.save()
        messages.info(request,'Course has been added successfully')
        return redirect('course')
def student(request):
    cd=Courses.objects.all()
    return render(request,'student.html',{'courses':cd})  
def add_student(request):
    if(request.method=='POST'):
        sname=request.POST['sname']
        address=request.POST['address']
        age=request.POST['age']
        sdate=request.POST['sdate']
        course=request.POST['course']
        courseID= Courses.objects.get(id=course)
        sd=Student(st_name=sname,address=address,age=age,sdate=sdate,courseID=courseID)
        sd.save()
        messages.info(request,'Student details saved!!')
        return redirect('show')
def show(request):
    std=Student.objects.all()
    return render(request,'show_details.html',{'std':std})  
def edit(request,pk):
    std=Student.objects.get(id=pk)
    cd=Courses.objects.all()
    return render(request,'edit.html',{'courses':cd,'student':std})  
def edit_student(request,pk):
    if(request.method=='POST'):
        std=Student.objects.get(id=pk)
        std.st_name=request.POST['sname']
        std.address=request.POST['address']
        std.age=request.POST['age']
        std.sdate=request.POST['sdate']
        courseid=request.POST['course']
        Course1=Courses.objects.get(id=courseid)
        std.courseID=Course1
        std.save()
        messages.info(request,'Student details Updated!!')
        return redirect('show')
def delete(request,pk):
    std=Student.objects.get(id=pk)
    std.delete()
    messages.info(request,'Student has been removed !!')
    return redirect('show')
