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

#Creates a form for student
def student_form(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            return render(request, 'students/student_form.html',{
                'form': form,
                'submitted': True
            })
    else:
        form = StudentForm()
    
    return render(request, 'students/student_form.html', {'form': form})
