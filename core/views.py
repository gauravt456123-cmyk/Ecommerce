from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')

def faqs(request):
    return render(request,"core/faqs.html")