from django.urls import path, include
from django.shortcuts import render
from .views import (
    ShowEmployeeList,
    CreateEmployee,
    UpdateEmployeeDetails,
    DeleteEmployee,
    RegisterUser,
    LoginUser,
    LogoutUser
)

urlpatterns = [
    path("list/", ShowEmployeeList, name="employee-list"),
    path("create/", CreateEmployee, name="create-employee"),
    path("update/<str:pk>/", UpdateEmployeeDetails, name="update-employee"),
    path("delete/<str:id>/", DeleteEmployee, name="delete-employee"),
    path("register/", RegisterUser, name="Register"),
    path("login/", LoginUser, name="Login"),
    path("logout/", LogoutUser, name="Logout"),
]
