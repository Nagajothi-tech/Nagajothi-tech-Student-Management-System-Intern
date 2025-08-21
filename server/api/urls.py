"""
URL configuration for mysite project.

The urlpatterns list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views
from .views import get_user_roles 

urlpatterns = [
   
    path('halls/', views.get_halls),
    path('student/<str:username>/', views.get_student_by_username),
    
    path('staffs/<str:username>/', views.get_staff_by_username),
    path('classrooms/', views.get_classrooms),
    path('hall_add/', views.post_Hall),
    path('student_add/', views.post_student),
    path('staff_add/', views.post_staff),
    
    path('classroom_add/', views.post_classroom),
    path('hall/delete/<int:pk>/', views.delete_hall),
    path('student/delete/<int:pk>/', views.delete_student),
    path('staff/delete/<int:pk>/', views.delete_staff),
    path('classroom/delete/<int:pk>/', views.delete_classroom),
    path('hall/update/<int:pk>/', views.update_hall),
    path('student/update/<int:pk>/', views.update_student),
    path('staff/update/<int:pk>/', views.update_staff),
    path('users/roles/', views.get_user_roles), 
    path('users/roles_add/',views.post_user_role),



]