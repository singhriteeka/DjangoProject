from django.shortcuts import render
from .forms import Testform

# Create your views here.
def index(request):
    form=Testform()
    if request.method=="POST":
        form=Testform(request.POST)
        if form.is_valid():
            print('Form validated sucessfully')
            print(type(form.cleaned_data))
            print(form.cleaned_data)
            return render (request,'index.html',context={
                'form':form,
                'is_post':True,
                'data':form.cleaned_data
            })
        else:
            print('Form Validated Failed')
    return render (request,'index.html',context={
        'form':form
    })