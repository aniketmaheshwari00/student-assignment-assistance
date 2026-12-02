from django.contrib import admin
from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('',views.adminhome),
    path('adminlogout/',views.adminlogout),
    path('adminprofile/',views.adminprofile),
    path('manageuser/',views.manageuser),
    path('updatestatus/',views.updatestatus),
    path('blockuser/',views.blockuser),
    path('addfaculty/',views.addfaculty),
    path('facultylist/',views.facultylist),
    path('blockfaculty/',views.blockfaculty),
    path('assignmentlist1/',views.assignmentlist1),
    path('editassignment/',views.editassignment),
    path('assignmentstatus/',views.assignmentstatus),
    path('paidassignment/',views.paidassignment),
    path('assigntofaculty/',views.assigntofaculty),
    path('paymentlist/',views.paymentlist),
    path('download_assignment/<int:assignmentno>/',views.download_assignment),
    path('completelist/',views.completelist),
    path('sendassignment/',views.sendassignment),
    path('sendassignmentlist/',views.sendassignmentlist),

]
