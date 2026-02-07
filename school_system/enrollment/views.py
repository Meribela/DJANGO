from django.http import HttpResponse
from .models import Student, Teacher, Course, Enrollment

def create_data(request):
    teacher = Teacher.objects.create(name="Mr. Tumamak")
    course = Course.objects.create(name="IPT", teacher=teacher)
    student = Student.objects.create(name="Meri Comique")
    Enrollment.objects.create(student=student, course=course)

    return HttpResponse("Data created")


def read_data(request):
    enrollments = Enrollment.objects.all()
    results = []

    for e in enrollments:
        results += f"{e.student.name} enrolled in {e.course.name} taught by {e.course.teacher.name}"

    return render(request, 'data_read.html', {'results': results})

def delete_student(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
        student.delete()
        message = f"Student {student.name} deleted successfully."
    except Student.DoesNotExist:
        message = "Student not found."

    return render(request, 'delete_student.html', {'message': message})