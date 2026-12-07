from django.shortcuts import render
from .forms import StudentForm

# Create your views here.

def home(request):
    return render(request, 'students/home.html')

#Creates a list of existing students
def student_list(request):
    students = [
        'Jon Ouellette',
        'Bob Ross',
        'Phil Seymour'
    ]

    return render(request, 'students/student_list.html', {'students': students})

# Creates a form for student
def student_form(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():

            # Collects submitted values from a user
            student_data = form.cleaned_data

            # Passes values to the results page
            return render(request, 'students/results.html', {
                'student_data': student_data
            })

    else:
        form = StudentForm()

    # Displays form and any validation errors
    return render(request, 'students/student_form.html', {'form': form})
