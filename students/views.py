from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Student
from .forms import StudentForm

def dashboard(request):
    total = Student.objects.count()
    active = Student.objects.filter(is_active=True).count()
    inactive = total - active
    return render(request, 'students/dashboard.html', {
        'total': total, 'active': active, 'inactive': inactive
    })

def student_list(request):
    students = Student.objects.all()

    # Search
    search = request.GET.get('search', '')
    if search:
        students = students.filter(Q(full_name__icontains=search) | Q(email__icontains=search))

    # Filter
    course_filter = request.GET.get('course', '')
    if course_filter:
        students = students.filter(course__icontains=course_filter)

    status_filter = request.GET.get('status', '')
    if status_filter == 'active':
        students = students.filter(is_active=True)
    elif status_filter == 'inactive':
        students = students.filter(is_active=False)

    # Sorting
    sort_by = request.GET.get('sort', 'full_name')
    if sort_by in ['full_name', '-full_name', 'enrollment_date', '-enrollment_date']:
        students = students.order_by(sort_by)

    # Pagination - 10 per page
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    courses = Student.objects.values_list('course', flat=True).distinct()

    return render(request, 'students/student_list.html', {
        'page_obj': page_obj, 'search': search,
        'course_filter': course_filter, 'status_filter': status_filter,
        'sort': sort_by, 'courses': courses
    })

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student registered successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})

def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, 'students/student_detail.html', {'student': student})

def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})