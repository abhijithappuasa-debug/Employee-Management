from django.urls import path

from .views import EmployeeCreateListViewCreate

urlpatterns = [

    path('employees/'),EmployeeCreateListViewCreate.as_view(),
]