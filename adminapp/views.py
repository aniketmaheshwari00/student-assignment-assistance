from django.shortcuts import render,redirect
from django.contrib.auth import logout

#for import model from main app
from myproject1.models import mstuser
from studentapp.models import mstassignment,payment1
import datetime
from . import models
#for email sending
from . import emailAPI
from django.http import HttpResponse

#for file downloading....................
from django.http import FileResponse
from django.conf import settings
import os
#ends here.............................

# Create your views here.

def adminhome(request):

    role=request.session.get("role")
    emailid=request.session.get("emailid")

    user=mstuser.objects.get(emailid=emailid)

    return render(request,"adminhome.html",{
        "role":role,
        "emailid":emailid,
        "fullname":user.fullname,
        "mobile":user.mobile
    })

def adminprofile(request):
   if request.method=="GET":
      emailid=request.session.get("emailid")
      result=mstuser.objects.filter(emailid=emailid)
      return render(request,"adminprofile.html",{"result":result})
   else:
      sno=request.POST.get("sno")
      fullname=request.POST.get("fullname")
      mobile=request.POST.get("mobile")
      pwd=request.POST.get("pwd")
      mstuser.objects.filter(sno=sno).update(fullname=fullname,mobile=mobile,pwd=pwd)
      #req save
      return redirect("/adminhome/adminprofile/")


def adminlogout(request):
   # del request.session["emailid"]
   # del request.session["fullname"]
   # del request.session["role"]
   logout(request)
   return redirect("/")

def manageuser(request):
   #for fetch students record
   res=mstuser.objects.filter(role="student")
   return render(request,"manageuser.html",{"res":res})

def updatestatus(request):
   #for fetch query string data
   sno=request.GET.get("sno")
   emailid=request.GET.get("emailid")
   pwd=request.GET.get("pwd")
   print(emailid,pwd)
   #for update status
   obj=mstuser.objects.filter(sno=sno).update(status=1)
   #mail sending
   emailAPI.sendMail(emailid,pwd)   
   return redirect("/adminhome/manageuser/")

def emailtesting(request):
   from . import emailAPItesting
   email= "aniketmaheshwari321@gmail.com"
   password= "aniket@123"
   res= emailAPItesting.sendMail(email,password)
   return HttpResponse(res)


def blockuser(request):
   #for fetch query string data
   sno=request.GET.get("sno")
   
   #for update status
   obj=mstuser.objects.filter(sno=sno).update(status=0)
   return redirect("/adminhome/manageuser/")


def addfaculty(request):
   if(request.method=="GET"):
      return render(request,"addfaculty.html",{"msg":""})
   else:
       #write save code here
       fullname=request.POST.get("fullname")
       mobile=request.POST.get("mobile")
       qualification=request.POST.get("qualification")
       skills=request.POST.get("skills")
       experience=request.POST.get("experience")
       emailid=request.POST.get("emailid")
       pwd=request.POST.get("pwd")
       #for current time and date
       x=datetime.datetime.now()
       info=x.strftime("%Y-%m-%d %H:%M:%S %p")
       msg="Add faculty Successfully"
       res=mstuser(fullname=fullname,mobile=mobile,qualification=qualification,
                          skills=skills,experience=experience,emailid=emailid,pwd=pwd,role="faculty",status=1,info=info)
       res.save()
       return render(request,"addfaculty.html",{"msg":msg})

def facultylist(request):
   #for fetch faculty record
   res=mstuser.objects.filter(role="faculty")
   return render(request,"facultylist.html",{"res":res})

def blockfaculty(request):
   #for fetch query string data
   sno=request.GET.get("sno")
   #for update status
   obj=mstuser.objects.filter(sno=sno).update(status=0)
   return redirect("/adminhome/facultylist/")

def assignmentlist1(request):
   emailid=request.session.get("emailid")
   #for fetch students record
   strsql=""" select a.sno_id,b.fullname,b.emailid,b.mobile,a.assignmentno,a.assigntitle,a.submitdate,a.targetdate,a.assignfile
   from studentapp_mstassignment as a
   inner join myproject1_mstuser as b on a.sno_id=b.sno
   where a.status=1"""
   res=mstassignment.objects.raw(strsql)
   print(type(res))
   print(res)
   return render(request,"assignmentlist1.html",{"res":res})

#for verify or reject assignment
def editassignment(request):
  if request.method=="GET":
    x=request.GET.get("temp")
    print("assign no-",x)
    strsql="""select a.sno_id,b.fullname,b.emailid,b.mobile,a.assignmentno,a.assigntitle,a.submitdate,a.targetdate,a.assignfile
    from studentapp_mstassignment as a
    inner join myproject1_mstuser as b on a.sno_id=b.sno
    where a.status=1 and a.assignmentno="""+x
    print(strsql)
    res=mstassignment.objects.raw(strsql)
    return render(request,"editassignment.html",{"res":res})
  else:
    #for save record in assignment table---------------------
    assignmentno=request.POST.get("assignmentno")
    studentemail=request.POST.get("studentemail")
    approvereject=request.POST.get("approvereject")
    print("app -",approvereject)
    remark=request.POST.get("remark")
    charges=request.POST.get("charges")  
    sno_id=request.POST.get("sno_id")     
    res=models.trnassignment(studentemail=studentemail,approvereject=approvereject,
                             remark=remark,charges=charges,facultyemail="",assigndatetime="",
                             solutionfile="",senddate="",workstatus=approvereject,
                             paymentstatus=0,sendstatus=0,assignmentno_id=assignmentno,
                             sno_id=sno_id)
    res.save()    
    #--------------------------------------------------------
    return render(request,"editassignment.html",{"res":""})

def assignmentstatus(request):
   return render(request,"assignmentstatus.html")  

def paidassignment(request):
   #for fetch students record
   strsql=""" SELECT a.paymentno,b.assignmentno,a.paymentdate,a.charges,b.assignfile,b.emailid 
   FROM studentapp_payment1 as a INNER JOIN studentapp_mstassignment as b on a.assignmentno_id=b.assignmentno 
   WHERE b.status=1 and a.status=1"""
   res=mstassignment.objects.raw(strsql)
   print(type(res))
   print(res)
   return render(request,"paidassignment.html",{"res":res})

def assigntofaculty(request):
   if request.method=="GET":
      assignmentno=request.GET.get("assignmentno")
      strsql="""select a.paymentno,b.assignmentno,a.paymentdate,a.charges,
      b.assigntitle,b.emailid from studentapp_payment1 as a 
      inner join studentapp_mstassignment as b on a.assignmentno_id=b.assignmentno
      inner join adminapp_trnassignment as c on a.assignmentno_id=c.assignmentno_id
      where b.status=1 and c.sendstatus=0 and a.assignmentno_id="""+assignmentno
      print(strsql)
      res=mstassignment.objects.raw(strsql)
      return render(request,"assigntofaculty.html",{"res":res})
   
   else:
      x=datetime.datetime.now()
      taskdate=x.strftime("%Y-%m-%d")
      facultyname=request.POST.get("facultyname")
      assignmentno=request.POST.get("assignmentno")
      res=models.taskassign(assignmentno_id=assignmentno,facultyname=facultyname,taskdate=taskdate)
      res.save()
      #for update status in mstassignment set status=2 which show task assgn
      obj=models.mstassignment.objects.filter(assignmentno=assignmentno).update(status=2)
      return redirect("/adminhome/")

#process for file download
def download_assignment(request, assignmentno):
    obj = mstassignment.objects.get(assignmentno=assignmentno)

    # assignfile is string when using raw()
    file_relative_path = obj.assignfile   # string value

    file_path = os.path.join(settings.MEDIA_ROOT, file_relative_path)

    response = FileResponse(open(file_path, 'rb'))
    response['Content-Type'] = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    response['Content-Disposition'] = f'attachment; filename="{os.path.basename(file_path)}"'

    return response

def paymentlist(request):

    strsql="""
    SELECT p.paymentno,
    a.assignmentno,
    a.assigntitle,
    a.emailid,
    p.charges,
    p.paymentdate
    FROM studentapp_payment1 p
    INNER JOIN studentapp_mstassignment a
    ON p.assignmentno_id=a.assignmentno
    WHERE p.status=1
    """
    res=models.payment1.objects.raw(strsql)
    return render(request,"paymentlist.html",{"res":res})

def completelist(request): 
  #for fetch students record
  strsql="""select b.assignmentno,b.assigntitle,b.emailid,a.facultyemail,a.solutionfile
  from adminapp_trnassignment as a 
  inner join studentapp_mstassignment as b on a.assignmentno_id=b.assignmentno
  where b.status=3"""  
  res=mstassignment.objects.raw(strsql)
  print(type(res))
  print(res)  
  return render(request,"completelist.html",{"res":res})

def sendassignment(request):
  if(request.method=="GET"):
   assignmentno=request.GET.get("assignmentno")
   #for fetch students record
   strsql="""select b.assignmentno,b.assigntitle,b.emailid,a.facultyemail,a.solutionfile
   from adminapp_trnassignment as a 
   inner join studentapp_mstassignment as b on a.assignmentno_id=b.assignmentno
   where b.status=3 and a.assignmentno_id="""+assignmentno  
   res=mstassignment.objects.raw(strsql)
   print(type(res))
   print(res)  
   return render(request,"sendassignment.html",{"res":res})
  else:
   assignmentno=request.POST.get("assignmentno")
   x=datetime.datetime.now()
   senddate=x.strftime("%Y-%m-%d %H:%M:%S %p")
   res=models.trnassignment.objects.filter(assignmentno_id=assignmentno).update(sendstatus=1,senddate=senddate)
   res1=models.mstassignment.objects.filter(assignmentno=assignmentno).update(status=4)
   print(assignmentno)
   print(senddate)
   print(res,res1)
   return redirect("/adminhome/assignmentstatus/")
  
def sendassignmentlist(request):
   res=models.trnassignment.objects.filter(sendstatus=1)
   return render(request,"sendassignmentlist.html",{"res":res})