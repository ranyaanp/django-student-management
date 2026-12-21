from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentTests(TestCase):
    def test_database_operations(self):
        # 1. Insert a student in the temporary test database.
        student = Student.objects.create(
            student_name='Zara', email='zara@example.com', phone='0000000000',
            course='MCA', age=22, joined_date=date(2026, 6, 1),
        )
        # 2. Retrieve all students.
        self.assertEqual(list(Student.objects.all()), [student])
        # 3. Retrieve by ID.
        record = Student.objects.get(id=student.id)
        self.assertEqual(record.student_name, 'Zara')
        # 4. Filter by course.
        self.assertEqual(list(Student.objects.filter(course='MCA')), [record])
        # 5. Update and read the saved value back.
        record.age = 23
        record.save()
        record.refresh_from_db()
        self.assertEqual(record.age, 23)
        # 6. Delete only the practice record.
        record.delete()
        self.assertFalse(Student.objects.filter(id=student.id).exists())
        # 7. Count the remaining students.
        self.assertEqual(Student.objects.count(), 0)

    def test_student_list(self):
        url = reverse('student_list')
        self.assertContains(self.client.get(url), 'No students yet.')
        for name, course in [('Zara', 'MCA'), ('Anu', 'BCA')]:
            Student.objects.create(
                student_name=name, email=f'{name}@example.com', phone='0000000000',
                course=course, age=21, joined_date=date(2026, 6, 1),
            )
        # 8. Order by name and verify the page displays the same order.
        ordered = Student.objects.order_by('student_name')
        self.assertEqual([s.student_name for s in ordered], ['Anu', 'Zara'])
        response = self.client.get(url)
        self.assertContains(response, 'Total students: 2')
        html = response.content.decode()
        self.assertLess(html.index('Anu'), html.index('Zara'))
        filtered = self.client.get(url, {'course': 'mca'})
        self.assertContains(filtered, 'Zara')
        self.assertNotContains(filtered, 'Anu')


class RegistrationTests(TestCase):
    def setUp(self):
        self.url = reverse('register_student')
        self.data = dict(student_name='Hida', email='hida@example.com',
                         phone='0123456789', course='MCA', age=22,
                         joined_date='2026-06-01')

    def test_registration(self):
        page = self.client.get(self.url)
        for field in self.data:
            self.assertContains(page, f'name="{field}"')
        response = self.client.post(self.url, self.data, follow=True)
        self.assertRedirects(response, reverse('student_list'))
        self.assertContains(response, 'Hida registered successfully.')
        self.assertEqual(Student.objects.get().phone, '0123456789')

    def test_invalid_registration(self):
        self.data.update(email='invalid', age=-1, course='')
        response = self.client.post(self.url, self.data)
        self.assertEqual(set(response.context['form'].errors), {'email', 'age', 'course'})
        self.assertContains(response, 'value="Hida"')
        self.assertFalse(Student.objects.exists())

# Create your tests here.
