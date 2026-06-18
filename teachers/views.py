from django.shortcuts import render, redirect
from .models import Teacher

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'teachers/teacher_list.html', {'teachers': teachers})

def add_teacher(request):
    if request.method == "POST":
        name = request.POST['name']
        subject = request.POST['subject']
        email = request.POST['email']
        phone = request.POST['phone']
        salary = request.POST['salary']   # 👈 NEW

        Teacher.objects.create(
            name=name,
            subject=subject,
            email=email,
            phone=phone,
            salary=salary                 # 👈 NEW
        )
        return redirect('teacher_list')

    return render(request, 'teachers/add_teacher.html')
