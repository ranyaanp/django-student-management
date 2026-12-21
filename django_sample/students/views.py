from django.shortcuts import render
from .models import Student


def home(request):
    context = {
        'name': 'Hida',
        'course': 'MCA',
        'mark': 80
    }
    return render(request, 'home.html', context)


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {
        'students': students
    })