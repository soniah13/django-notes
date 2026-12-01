from django.shortcuts import render

# Create your views here.

# this is where you write your system logic funtionalities
def index(request):
    return render(request, "index.html")