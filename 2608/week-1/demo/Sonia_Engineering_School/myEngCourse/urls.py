from django.urls import path
from . import views

urlpatterns = [
    path("course/",  views.course_list, name="eng_course_topics")
]