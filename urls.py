"""career_guide URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.1/topics/http/urls/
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
from attendance import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('add-staff',views.register,name='add_staff'),
    path('login',views.login_view,name='login'),
    path('admin-login',views.login_view,name='admin_login'),
    path('staff-login',views.login_view,name='staff_login'),
    path('logout',views.logout_view,name='logout'),
    path("academic-year/",views.create_academic_year, name="academic_year"),
    path("departments/",views.department_list_create, name="department_list"),
    path("sections/",views.section_list_create, name="section_list"),
    path("students/",views.student_list_create, name="student_list"),
    path("attendance/",views.attendance_list_create, name="attendance_list"),
    path("attendance-report/",views.attendance_report, name="attendance_report"),
    path("my-attendance/",views.student_attendance_view, name="student_attendance"),
]

