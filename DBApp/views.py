from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Employee, Department


@login_required(login_url='login')
def home(request):
    return render(request, 'DBApp/home.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'DBApp/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'DBApp/login.html')


@login_required(login_url='login')
def dashboard(request):
    employees = Employee.objects.filter(user=request.user)

    return render(request, 'DBApp/dashboard.html', {
        'employees': employees
    })


def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'DBApp/registration.html', {
                'error': 'Password not matched'
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'DBApp/registration.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(username=username, password=password)

        return redirect('login')

    return render(request, 'DBApp/registration.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def add_department(request):
    if request.method == "POST":
        dept_no = request.POST.get("dept_no")
        dept_name = request.POST.get("dept_name")

        Department.objects.create(
            dept_no=dept_no,
            dept_name=dept_name
        )

        return redirect('view_department')

    return render(request, 'DBApp/add_department.html')


def view_department(request):
    departments = Department.objects.all().order_by('-id')

    return render(request, 'DBApp/view_department.html', {
        'departments': departments
    })

def delete_department(request, id):
    dept = get_object_or_404(Department, id=id)
    dept.delete()
    return redirect('view_department')


def edit_department(request, id):
    dept = get_object_or_404(Department, id=id)

    if request.method == "POST":
        dept.dept_no = request.POST.get("dept_no")
        dept.dept_name = request.POST.get("dept_name")
        dept.save()

        return redirect('view_department')

    return render(request, 'DBApp/edit_department.html', {
        'dept': dept
    })



def add_employee(request):
    departments = Department.objects.all()

    if request.method == "POST":
        emp_id = request.POST.get("emp_id")
        name = request.POST.get("name")
        dept_id = request.POST.get("department")
        salary = request.POST.get("salary")
        photo = request.FILES.get("photo")

        department = Department.objects.get(id=dept_id)

        employee = Employee(
            user=request.user,
            emp_id=emp_id,
            name=name,
            department=department,
            salary=salary
        )

        if photo:
            employee.photo = photo

        employee.save()

        return redirect('view_employees')

    return render(request, 'DBApp/add_employee.html', {
        'departments': departments
    })


def view_employees(request):
    employees = Employee.objects.all().order_by('-id')

    return render(request, 'DBApp/view_employees.html', {
        'employees': employees
    })


def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    return redirect('view_employees')
