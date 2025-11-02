
from django.http import HttpResponse
from django.shortcuts  import render
def meHere(request):
    return HttpResponse("hey welcome to django")
def home(request):
    # return HttpResponse("Welcome to home page")
    return render(request,"sai.html")