from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student
from .forms import StudentForm


def home(request):
    context = {
        'name': 'Hiba',
        'course': 'MCA',
        'college': 'Devagiri',
        'is_student': True,
        'students': ['Ananya', 'Hiba', 'Rinsha', 'Shahana']
    }

    return render(request, 'students/home.html', context)


def about(request):
    return render(request, 'students/about.html')


def contact(request):
    return render(request, 'students/contact.html')


def student_list(request):
    students = Student.objects.all()

    return render(request, 'students/student_list.html', {
        'students': students
    })


def register_student(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Student registered successfully!')
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request, 'students/register.html', {
        'form': form
    })