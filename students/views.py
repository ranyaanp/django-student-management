
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .forms import StudentForm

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


def student_register(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student registered successfully!')
            return redirect('student_register')

    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {'form': form})
