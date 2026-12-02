from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.facultyhome),
    path('facultyprofile/',views.facultyprofile),
    path('viewtask/',views.viewtask),
    path('selecttask/',views.selecttask),
    path('facultylogout/',views.facultylogout),
]