from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})

    return render(request, 'login.html')


# def dashboard(request):
#     return render(request, 'dashboard.html')
from students.models import Student
from teachers.models import Teacher
from results.models import Result

def dashboard(request):
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_results = Result.objects.count()

    return render(request, 'dashboard.html', {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_results': total_results,
    })



def logout_view(request):
    logout(request)
    return redirect('login')
