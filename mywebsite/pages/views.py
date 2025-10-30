from django.shortcuts import render

def home(request):
    return render(request, 'shared/home.html')

def about(request):
    return render(request, 'shared/about.html')
