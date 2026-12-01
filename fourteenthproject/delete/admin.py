from django.contrib import admin
from .models import Dress

# Register your models here.
@admin.register(Dress)
class DressAdmin(admin.ModelAdmin):
    list_display=(
        'name',
        'cost',
        'phone',
        'email',
        'rating'
    )
