"""
URL configuration for Newproj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from Newapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.LoginpageResponse, name='login'),
    path('login', views.LoginpageResponse),
    path('register', views.RegisterpageResponse, name='register'),
    path('success', views.SuccesspageResponse, name='success'),

    path('todo', views.TodopageResponse, name='todo'),
    path('task', views.taskpage, name='task'),
    path('addtask', views.addtask, name='addtask'),
    path('delete/<int:id>', views.delete, name='delete'),
    path('toggle/<int:id>', views.toggle_task, name='toggle'),
]