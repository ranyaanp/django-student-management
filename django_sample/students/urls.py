from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('students/', views.student_list, name='student_list'),
    path('students/register/', views.register_student, name='register_student'),
]
