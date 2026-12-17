from django.shortcuts import render

NAVIGATION = [
    ("home", "Home"),
    ("about", "About"),
    ("contact", "Contact"),
    ("student_list", "Student List"),
]


def home(request):
    context = {
        "navigation": NAVIGATION,
        "title": "Home",
        "welcome": "Welcome to the Students app!",
    }
    return render(request, "students/home.html", context)


def about(request):
    context = {
        "navigation": NAVIGATION,
        "title": "About",
        "description": "This Django app brings the student directory and team contact details together in one place.",
    }
    return render(request, "students/about.html", context)


def contact(request):
    context = {"navigation": NAVIGATION, "title": "Contact", "email": ""}
    return render(request, "students/contact.html", context)


def student_list(request):
    context = {"navigation": NAVIGATION, "title": "Student List", "students": []}
    return render(request, "students/student_list.html", context)
