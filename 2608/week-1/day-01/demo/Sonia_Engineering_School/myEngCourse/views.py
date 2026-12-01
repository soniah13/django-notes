from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def course_list(request):
    courses = [
        {"name":"Python", "description":"Easiest language ever"},
        {"name": "JS", "description":"Interesting lang"},
        {"name": "Django", "description":"Child to python"}
    ]
    context = {"courses":courses}
    return render(request, "course_list.html", context)