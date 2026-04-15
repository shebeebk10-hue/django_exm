from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-department/', views.add_department, name='add_department'),
    path('view-department/', views.view_department, name='view_department'),
    path('add-employee/', views.add_employee, name='add_employee'),
    path('view-employees/', views.view_employees, name='view_employees'),
    path('delete-employee/<int:id>/', views.delete_employee, name='delete_employee'),
    path('view-employees/', views.view_employees, name='view_employees'),
    path('delete-department/<int:id>/', views.delete_department, name='delete_department'),
    path('edit-department/<int:id>/', views.edit_department, name='edit_department'),


]
