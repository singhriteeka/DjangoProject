from django.shortcuts import render
from .forms import TestFrom
# Create your views here.
def base(request):
        form = TestFrom(request.POST)
        if form.is_valid():
            # print('form validation successfull')
            # print(form.cleaned_data)
            college_name=form.cleaned_data.get('college_name')
            other_college_name=form.cleaned_data.get('other_college_name')
            return render(request,'base.html',{
                'is_post':True,
                'college':college_name if college_name!='others' else other_college_name
            })
        
        else:
            print('form validation failed')

        return render(request,'base.html',{
            'is_post':False,
            'form':form,
        })