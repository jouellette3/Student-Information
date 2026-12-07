from django import forms

#Creates form for student information
class StudentForm(forms.Form):


    MAJOR_CHOICES = [
        ('Computer Science', 'Computer Science'),
        ('Business', 'Business'),
        ('Engineering', 'Engineering'),
        ('General Studies', 'General Studies'),
        ('Other', 'Other')
    ]

    STANDING_CHOICES = [
        ('Freshman', 'Freshman'),
        ('Sophomore', 'Sophomore'),
        ('Junior', 'Junior'),
        ('Senior', 'Senior')
    ]

    LANGUAGES_KNOWN_CHOICES = [
        ('Python', 'Python'),
        ('C++', 'C++'),
        ('C#', 'C#'),
        ('Java', 'Java'),
        ('Javascript', 'Javascript'),
        ('SQL', 'SQL')
    ]
    
    #User inputs student name
    student_name = forms.CharField(
        label='Student Name',
        max_length=100,
        widget=forms.TextInput(),
        required = True,
        error_messages = {'required': 'Student name can not be left blank!'}
    )

    #User inputs student id
    student_id = forms.CharField(
        label="Student ID",
        max_length = 20,
        widget = forms.TextInput(),
        required = True,
        error_messages = {'required': 'Student ID can not be left blank! Enter a four digit ID.'}
    )

    #User chooses student's major
    major = forms.ChoiceField(
        choices = MAJOR_CHOICES,
        widget = forms.Select()
    )

    #User chooses class standing
    class_standing = forms.ChoiceField(
        choices = STANDING_CHOICES,
        widget = forms.RadioSelect()
    )

    #User chooses what programming languages a student has learned, not required
    programming_languages = forms.MultipleChoiceField(
        label = 'Programming languages known:',
        choices = LANGUAGES_KNOWN_CHOICES,
        widget = forms.CheckboxSelectMultiple(),
        required = False
    )

    #User inputs expected graduation year
    graduation_year = forms.IntegerField(
        label = 'Graduation Year',
        widget = forms.NumberInput()
    )

    #User can make additional comments, not required
    comments = forms.CharField(
        label = 'Additional comments',
        widget = forms.Textarea(),
        required=False
    )