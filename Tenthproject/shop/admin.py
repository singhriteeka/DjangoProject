from django.contrib import admin
from .models import shop

# Register your models here.
@admin.register(shop)
class shopAdmin(admin.ModelAdmin):
    list_display=['name','owner_name','starting_year','value','owner_mail','owner_phone']