from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import StudentForm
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


def register_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f'{student.student_name} registered successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'register_student.html', {'form': form})


def student_list(request):
    students = Student.objects.order_by('student_name', 'id')
    course = request.GET.get('course', '').strip()
    if course:
        students = students.filter(course__iexact=course)
    return render(request, 'student_list.html', {
        'students': students,
        'course': course,
        'total': Student.objects.count(),
    })
