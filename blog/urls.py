from django.urls import path,include
from . import views

urlpatterns = [
    path("", views.home, name="home"),            # the homepage
    path("about/", views.about, name="about"),
    path("calculator/", views.simple_calculator, name="simple_calculator"),
    path("student_list/", views.student_list, name="student_list"),
    path("studentbyrollno/",views.student_by_rollno,name="student_by_rollno"), # /about/
path("addstudent/", views.add_student, name="add_student"),
]
