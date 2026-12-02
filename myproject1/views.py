from django.shortcuts import render,redirect
from django.http import HttpResponse
#for import model
from . import models
#for date and time module
import datetime
#for otp sending
import random
from django.core.mail import send_mail
from django.conf import settings



def home(request):
    return render(request,"index.html")

def register(request):
    if(request.method=="GET"):
     return render(request,"register.html",{"msg":""})
    else:
       #write save code here
       fullname=request.POST.get("fullname")
       mobile=request.POST.get("mobile")
       emailid=request.POST.get("emailid")
       pwd=request.POST.get("pwd")
       #for current time and date
       x=datetime.datetime.now()
      #  status=0 #in-active user
       info=x.strftime("%Y-%m-%d %H:%M:%S %p")
       #print("date=",info)
       msg="register successfully"
       res=models.mstuser(fullname=fullname,mobile=mobile,qualification="",
                          skills="",experience=0,emailid=emailid,pwd=pwd,role="student",status=0,info=info)
       res.save()
       return render(request,"register.html",{"msg":msg})
    
#for email id checking
def getemail(request):
  #for fetch query string value
  emailid=request.GET.get("emailid")
  print(emailid)
  res=models.mstuser.objects.filter(emailid=emailid)
  if len(res)>0:
     return HttpResponse("Email id already Exists")  
 
  return render(request,"getemail.html")
#.......................................................

def getmobile(request):
  #for fetch query string value
  mobile=request.GET.get("mobile")
  print(mobile)
  res=models.mstuser.objects.filter(mobile=mobile)
  if len(res)>0:
     return HttpResponse("Mobile Number already Exists")  
 
  return render(request,"getmobile.html")
#.......................................................


def login(request):
   if request.method=="GET":
      return render(request,"login.html",{"msg":""})
   else:
      #write save code here
      emailid=request.POST.get("emailid")
      pwd=request.POST.get("pwd")
      #select * from mstuser where emailid="" and pwd=""
      res=models.mstuser.objects.filter(emailid=emailid,pwd=pwd,status=1)
      if len(res)>0:
         print("login success")
         msg="login success"
         #for redirect user according to role........................
         role=res[0].role
         print("role=",role)
         mobile=res[0].mobile
         sno=res[0].sno
         fullname=res[0].fullname
         #for create session----------------
         request.session["emailid"]=emailid
         request.session["role"]=role
         request.session["mobile"]=mobile
         request.session["sno"]=sno
         request.session["fullname"]=fullname
         
         if(role=="admin"):
            return redirect("/adminhome/")
         elif(role=="student"):
            return redirect("/studenthome/")
         elif(role=="faculty"):
            return redirect("/facultyhome/")
         else:
            return redirect("/login/")
         #....................

      else:
         print("Invalid emailid and password") 
         msg="Invalid emailid and password"  
      return render(request,"login.html",{"msg":msg})  
   
    
def forgotpassword(request):
    if request.method=="GET":
        return render(request,"forgotpassword.html",{"msg":""})
    emailid=request.POST.get("emailid")
    res=models.mstuser.objects.filter(emailid=emailid)
    if len(res)>0:
        otp=random.randint(1000,9999)
        request.session['otp']=otp
        request.session['emailid']=emailid       
        send_mail(
            "Password Reset OTP",
            "Your OTP is "+str(otp),
            settings.EMAIL_HOST_USER,
            [emailid],
            fail_silently=False
        )

        return redirect('/verificationform/')

    else:
        msg="Email not registered"
        return render(request,"forgotpassword.html",{"msg":msg})

def verificationform(request):

    if request.method=="GET":
        return render(request,"verificationform.html",{"msg":""})

    userotp=request.POST.get("otp")
    newpwd=request.POST.get("newpwd")

    otp=request.session.get("otp")
    emailid=request.session.get("emailid")

    if str(otp)==userotp:

        models.mstuser.objects.filter(emailid=emailid).update(pwd=newpwd)

        msg="Password Reset Successful"
        return redirect('/login/')

    else:
        msg="Invalid OTP"

    return render(request,"verificationform.html",{"msg":msg})
