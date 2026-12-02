from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home),
    path('register/',views.register),
    path('getemail/',views.getemail),
    path('getmobile/',views.getmobile),
    path('login/',views.login),
    path('forgotpassword/',views.forgotpassword),
    path('verificationform/',views.verificationform),
    path('adminhome/',include('adminapp.urls')),
    path('studenthome/',include('studentapp.urls')),
    path('facultyhome/',include('facultyapp.urls')),
]
