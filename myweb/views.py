from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm

# Display all students
def home(request):
    students = Student.objects.all()
    return render(request, 'website/index.html', {'students': students})


# Add Student
def add_student(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = StudentForm()

    return render(request, 'website/add.html', {'form': form})


# Update Student
def update_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == "POST":

        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = StudentForm(instance=student)

    return render(request, 'website/update.html', {'form': form})


# Delete Student
def delete_student(request, id):

    student = Student.objects.get(id=id)
    student.delete()

    return redirect('/')