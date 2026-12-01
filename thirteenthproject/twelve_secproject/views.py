from django.shortcuts import render
from .models import Book

# Create your views here.
def home(request):
    books=Book.objects.all()
    # filter
    books=Book.objects.filter(rating=5)
    books=Book.objects.filter(price=444)

    # Field Lookups(gt=greater than ,lt,gte,lte=less than equal to and exact)
    books = Book.objects.filter(price__gt=444)
    books=Book.objects.filter(price__lte=500)
    books=Book.objects.filter(rating__lt=4,price__gte=400)
    books=Book.objects.filter(price__gte=600).filter(rating__lt=4)
    books=Book.objects.filter(rating__exact=4)

    return render(request,'home.html',context={
        'Books':books
    })