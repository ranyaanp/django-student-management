from django.template.loader import render_to_string
from django.test import SimpleTestCase
from django.urls import reverse


class PageTests(SimpleTestCase):
    def test_pages_share_navigation(self):
        pages = {
            "home": "Welcome to the Students app!",
            "about": "About this app",
            "contact": "contact email yet",
            "student_list": "No students yet.",
        }
        for route, message in pages.items():
            with self.subTest(route=route):
                response = self.client.get(reverse(route))
                self.assertTemplateUsed(response, "students/base.html")
                self.assertTemplateUsed(response, f"students/{route}.html")
                self.assertContains(response, message)
                self.assertContains(response, 'aria-current="page"', count=1)
                for destination in pages:
                    self.assertContains(response, f'href="{reverse(destination)}"')

    def test_directory_with_students(self):
        html = render_to_string("students/student_list.html", {"students": ["Asha", "Sam"]})
        self.assertInHTML("<li>Asha</li>", html)
        self.assertInHTML("<li>Sam</li>", html)
        self.assertNotIn("No students yet.", html)

    def test_contact_with_email(self):
        html = render_to_string("students/contact.html", {"email": "team@example.com"})
        self.assertIn("mailto:team@example.com", html)
