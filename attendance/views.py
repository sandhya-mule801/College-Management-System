from django.shortcuts import render, redirect
from .models import Attendance
from students.models import Student

def attendance_list(request):
    records = Attendance.objects.all()
    return render(request, 'attendance/attendance_list.html', {'records': records})

def add_attendance(request):
    students = Student.objects.all()

    if request.method == "POST":
        student_id = request.POST['student']
        date = request.POST['date']
        status = request.POST['status']

        student = Student.objects.get(id=student_id)

        Attendance.objects.create(
            student=student,
            date=date,
            status=status
        )
        return redirect('attendance_list')

    return render(request, 'attendance/add_attendance.html', {'students': students})
