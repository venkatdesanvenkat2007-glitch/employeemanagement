from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", auth_views.LoginView.as_view(template_name="employees/login.html"), name="login"),
    path("employees/", views.employee_list, name="employee_list"),
    path("employees/add/", views.add_employee, name="add_employee"),
    path("employees/<int:employee_id>/edit/", views.edit_employee, name="edit_employee"),
    path("employees/<int:employee_id>/delete/", views.delete_employee, name="delete_employee"),
    path("logout/", views.logout_user, name="logout"),
]
