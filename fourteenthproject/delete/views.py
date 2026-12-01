from django.shortcuts import render
from .models import Dress

# Create your views here.
def index(request):
    dr=Dress.objects.all()
    # dr=[Dress.objects.get(id=1)] #error due to {% for dr in Dress %}
    # print(dr)
    # dr=Dress.objects.all().exclude(rating=4)
    # dr=Dress.objects.all().order_by('-cost')[:5]
    # dr=Dress.objects.filter(rating=4).count() #error due to {% for dr in Dress %}
    # dr=Dress.objects.filter(id=111).exists() #error due to {% for dr in Dress %}
    print(dr)
    return render(request,'index.html',{'Dress':dr})

def delete(request,id):
    dr=Dress.objects.filter(id=id)
    dr.delete()

    return render(request,'index.html',{'Dress':dr})