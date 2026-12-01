from django.contrib import admin
from django.urls import path
from delete import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('delete/<int:id>/',views.delete,name='delete')
]
