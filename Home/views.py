from django.shortcuts import render

def homepage(request):
    return render(request, 'Home/pages/index.html')

def algorithms(request):
    return render(request, 'Home/pages/algorithms.html')