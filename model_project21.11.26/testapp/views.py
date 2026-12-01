from django.shortcuts import render
from .models import Student
# Create your views here.
def index(request) :
    student_list = Student.objects.all()
    # print(student_list)
    return render(request, 'index.html', context={
        'students' : student_list
    })