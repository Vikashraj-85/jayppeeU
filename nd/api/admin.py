from django.contrib import admin
from api.models import Student

class StudentModel(admin.ModelAdmin):
    list_display=('name','age','email','add')
    
# Register your models here.
admin.site.register(Student,StudentModel)
