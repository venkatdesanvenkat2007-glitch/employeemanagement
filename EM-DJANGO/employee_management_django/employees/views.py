from django.contrib.auth.models import User
from django.db import transaction
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Employee


def is_admin(user):
    return user.is_authenticated and user.is_staff


@login_required
def employee_list(request):
    employees = Employee.objects.all().order_by("id")
    return render(request, "employees/employee_list.html", {"employees": employees})



# def add_employee(request):
#     if request.method == "POST":
#         Employee.objects.create(
#             name=request.POST["name"].strip(),
#             email=request.POST["email"].strip(),
#             department=request.POST["department"].strip(),
#             salary=request.POST["salary"],
#         )
#         return redirect("employee_list")
#     return render(request, "employees/employee_form.html")
@login_required
@user_passes_test(is_admin)
def add_employee(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        with transaction.atomic():

            user = User.objects.create_user(
                username=username,
                password=password
            )

            Employee.objects.create(
                user=user,
                name=request.POST['name'],
                email=request.POST['email'],
                department=request.POST['department'],
                salary=request.POST['salary']
            )

        return redirect('employee_list')

    return render(request, 'employees/employee_form.html')
@login_required
@user_passes_test(is_admin)
def edit_employee(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    if request.method == "POST":
        employee.name = request.POST["name"].strip()
        employee.email = request.POST["email"].strip()
        employee.department = request.POST["department"].strip()
        employee.salary = request.POST["salary"]
        employee.save()
        return redirect("employee_list")
    return render(request, "employees/employee_form.html", {"employee": employee})


@login_required
@user_passes_test(is_admin)
@require_POST
def delete_employee(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    employee.delete()
    return redirect("employee_list")


@login_required
@require_POST
def logout_user(request):
    logout(request)
    return redirect("login")
