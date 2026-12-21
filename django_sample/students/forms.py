from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    age = forms.IntegerField(min_value=1)

    class Meta:
        model = Student
        fields = ['student_name', 'email', 'phone', 'course', 'age', 'joined_date']
        widgets = {
            'phone': forms.TextInput(attrs={'type': 'tel'}),
            'joined_date': forms.DateInput(format='%Y-%m-%d', attrs={'type': 'date'}),
        }
