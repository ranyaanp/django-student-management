from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    context = {
        'name': 'Krishnendu',
        'course': 'MCA',
        'subjects': ['Python', 'Django', 'HTML', 'CSS'],
        'is_student': True
    }
    return render(request, 'students/home.html', context)

def about(request):
    return render(request, 'students/about.html')

def contact(request):
    return render(request, 'students/contact.html')

def student_list(request):
    return HttpResponse("Welcome to Student List Page")