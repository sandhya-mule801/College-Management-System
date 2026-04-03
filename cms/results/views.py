from django.shortcuts import render, redirect, get_object_or_404
from .models import Result
from students.models import Student

def result_list(request):
    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(
            name__icontains=query
        ) | Student.objects.filter(
            roll_no__icontains=query
        )
    else:
        students = Student.objects.all()

    return render(request, 'results/result_list.html', {'students': students})


def add_result(request):
    students = Student.objects.all()

    if request.method == "POST":
        student_id = request.POST['student']
        subject = request.POST['subject']
        marks = request.POST['marks']
        grade = request.POST['grade']

        student = Student.objects.get(id=student_id)

        Result.objects.create(
            student=student,
            subject=subject,
            marks=marks,
            grade=grade
        )
        return redirect('result_list')

    return render(request, 'results/add_result.html', {'students': students})

def view_result(request, id):
    student = get_object_or_404(Student, id=id)
    results = Result.objects.filter(student=student)

    total_marks = 0
    fail = False

    for r in results:
        total_marks += r.marks
        if r.marks < 35:   # 35 se kam = fail
            fail = True

    subject_count = results.count()
    percentage = 0
    if subject_count > 0:
        percentage = total_marks / subject_count

    status = "FAIL" if fail else "PASS"

    return render(request, 'results/view_result.html', {
        'student': student,
        'results': results,
        'total_marks': total_marks,
        'percentage': percentage,
        'status': status
    })

from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import Result
from students.models import Student
from django.shortcuts import get_object_or_404

def download_result_pdf(request, id):
    student = get_object_or_404(Student, id=id)
    results = Result.objects.filter(student=student)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="result_{student.name}.pdf"'

    p = canvas.Canvas(response)

    y = 800
    p.setFont("Helvetica", 12)

    p.drawString(100, y, f"Marksheet of {student.name}")
    y -= 40

    p.drawString(100, y, "Subject")
    p.drawString(300, y, "Marks")
    p.drawString(400, y, "Grade")
    y -= 20

    total_marks = 0
    fail = False

    for r in results:
        p.drawString(100, y, r.subject)
        p.drawString(300, y, str(r.marks))
        p.drawString(400, y, r.grade)
        y -= 20

        total_marks += r.marks
        if r.marks < 35:
            fail = True

    subject_count = results.count()
    percentage = total_marks / subject_count if subject_count > 0 else 0
    status = "FAIL" if fail else "PASS"

    y -= 40
    p.drawString(100, y, f"Total Marks: {total_marks}")
    y -= 20
    p.drawString(100, y, f"Percentage: {percentage:.2f}%")
    y -= 20
    p.drawString(100, y, f"Status: {status}")

    p.showPage()
    p.save()

    return response
