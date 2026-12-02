from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.studenthome),
    path('studentlogout/',views.studentlogout),
    path('addassignment/',views.addassignment),
    path('studentprofile/',views.studentprofile),
    path('assignmentlist2/',views.assignmentlist2),
    path('sendassignmentlist1/',views.sendassignmentlist1),
    path('createpayment/',views.createpayment),
    path('success/',views.success),
    path('paymenthistory/',views.paymenthistory),
]