from django.shortcuts import render

def home(request):
    return render(request, 'scindex.html')

def about(request):
    return render(request, 'aboutme.html')
