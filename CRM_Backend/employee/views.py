from django.shortcuts import render, redirect
from .models import Employee
from django.contrib.auth.decorators import login_required, login_not_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from datetime import date

# Create your views here.


@login_not_required
def ShowEmployeeList(request):
    search_query = request.GET.get("search", "")
    if search_query:
        employeeList = Employee.objects.filter(
            first_name__icontains=search_query
        ) | Employee.objects.filter(last_name__icontains=search_query)
    else:
        employeeList = Employee.objects.all()
    if request.user.is_authenticated:
        context = {"employees": employeeList, "username": request.user.username}
    else:
        context = {"employees": None} 
    return render(request, "employee/list.html", context)


@login_required(login_url="/employee/login/")
@csrf_exempt
def CreateEmployee(request):
    if request.method == "POST":
        data = dict(request.POST)
        fn = request.POST["first_name"]
        mn = request.POST["middle_name"]
        ln = request.POST["last_name"]
        slr = request.POST["salary"]
        e = Employee.objects.create(
            first_name=fn, middle_name=mn, last_name=ln, salary=slr
        )
        if e is not None:
            return redirect(ShowEmployeeList)
    else:
        return render(request, "employee/create.html")


@login_required(login_url="/employee/login/")
@csrf_exempt
def UpdateEmployeeDetails(request, pk):
    if request.method == "POST":
        data = request.POST
        employee = Employee.objects.filter(pk=pk).first()
        employee.first_name = data["first_name"]
        employee.middle_name = data["middle_name"]
        employee.last_name = data["last_name"]
        employee.salary = data["salary"]
        employee.save()
        return redirect(ShowEmployeeList)
    else:
        employee = Employee.objects.filter(pk=pk).first()
        context = {"employee": employee}
        return render(request, "employee/edit.html", context)


@login_required(login_url="/employee/login/")
def DeleteEmployee(request, id):
    employee = Employee.objects.get(pk=id)
    employee.delete()
    return redirect(ShowEmployeeList)


@login_not_required
@csrf_exempt
def LoginUser(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(ShowEmployeeList)
    else:
        return render(request, "employee/login.html")


@login_required
@csrf_exempt
def LogoutUser(request):
    logout(request)
    return redirect(ShowEmployeeList)


@login_not_required
@csrf_exempt
def RegisterUser(request):
    if request.method == "POST":
        print(request.POST)
        username = request.POST["username"]
        email = request.POST["email"]
        firstName = request.POST["first_name"]
        lastName = request.POST["last_name"]
        password = request.POST["password"]
        u = User.objects.create(
            username=username, email=email, first_name=firstName, last_name=lastName
        )
        u.set_password(password)
        u.save()
        return redirect(LoginUser)
    else:
        return render(request, "employee/register.html")
