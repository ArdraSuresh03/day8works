from django.shortcuts import render

def home(request):
    return render(request, 'corepages/home.html')

def about(request):
    return render(request, 'corepages/about.html')

def contact(request):
    return render(request, 'corepages/contact.html')
