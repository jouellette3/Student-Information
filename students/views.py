from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'students/home.html')

def student_list(request):
    students = [
        'Jon Ouellette',
        'Bob Ross',
        'Phil Seymour'
    ]

    return render(request, 'students/student_list.html', {'students': students})
