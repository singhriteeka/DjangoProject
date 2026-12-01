from django.shortcuts import render
from .forms import TestForm

# Create your views here.
def index(request):
    form = TestForm()
    if request.method=='POST':
        return render(request,'success.html')
    return render (request,'index.html',{
        'form':form,
    })