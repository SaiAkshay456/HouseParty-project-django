from django.shortcuts import render

# Create your views here.

def appHome(request):
    return render(request,"index.html")

def messageMe(request):
    return render(request,'message.html')