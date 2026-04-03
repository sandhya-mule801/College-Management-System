from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        roll_no = request.POST['roll_no']
        course = request.POST['course']
        email = request.POST['email']
        phone = request.POST['phone']
        fees = request.POST['fees']

        Student.objects.create(
            name=name,
            roll_no=roll_no,
            course=course,
            email=email,
            phone=phone,
            fees=fees
        )
        return redirect('student_list')

    return render(request, 'students/add_student.html')

def student_detail(request, id):   # ✅ NEW
    student = get_object_or_404(Student, id=id)
    return render(request, 'students/student_detail.html', {'student': student})
