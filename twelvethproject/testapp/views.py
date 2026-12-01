from django.shortcuts import render
from .models import Student
# Create your views here.
def index_view(request):
    student_list = Student.objects.all()
    print(student_list)
    return render(request,'index.html',{

        'student_list': student_list

    })