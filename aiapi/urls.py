from django.urls import path,include
from . import views

urlpatterns = [
    path("text/",views.text_generator,name="text_generator"),
    path("quiz/",views.generate_quiz,name="generate_quiz"),

              # the homepage
]
