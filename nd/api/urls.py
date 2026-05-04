from django.urls import path
from . import views
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home1),
    path('test/', views.test),
    path('req',views.req),
    path('students/', views.student_list),
    path('students/<int:id>/', views.student_detail),
    path('shows',views.show),
    path('static',views.static),
    path('extend1/',views.extend1),
    path('extend2/',views.extend2,name="vikku"),
    path('userform',views.userForm,name="form"),
    path('submitform',views.submitform,name="submitform"),
    path('showData/',views.showData, name="showD"),
    # path('showStudentData/<id>',views.showSData, name="showSD"), both function are same but i am using slug instead of id in below function or path
    path('showStudentData/<slug>',views.showSData, name="showSD"),
]