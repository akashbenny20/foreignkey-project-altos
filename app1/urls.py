from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-course/', views.add_course, name='add_course'),
     path('add-coursedb/', views.add_coursedb, name='add_coursedb'),
    path('add-student/', views.add_student, name='add_student'),
    path('add-studentdb/', views.add_studentdb, name='add_studentdb'),
    path('show-students/', views.show_details, name='show_details'),
    path('edit-student/<int:pk>/', views.edit_student, name='edit_student'),
     path('edit-db/<int:pk>/', views.editdb, name='editdb'),
    path('delete-student/<int:pk>/', views.delete_student, name='delete_student'),
]

