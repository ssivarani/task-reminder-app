from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='task'),
    path('login/', views.login_view, name='login'),
    path('logout/',views.logout_view,name='logout'),
    path("register/", views.register, name="register"),
    path("logic/", views.logic, name="logic"),
    path('delete-task/<int:task_id>/', views.delete_task, name='delete_task'),
    path('edit-task/<int:task_id>/', views.edit_task, name='edit_task'),
]
