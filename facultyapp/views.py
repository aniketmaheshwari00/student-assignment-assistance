from django.shortcuts import render,redirect
from django.contrib.auth import logout
from studentapp.models import mstassignment
from adminapp.models import taskassign,mstuser,trnassignment
from django.core.files.storage import FileSystemStorage

# Create your views here.
def facultyhome(request):

    role=request.session.get("role")
    emailid=request.session.get("emailid")

    user=mstuser.objects.get(emailid=emailid)

    return render(request,"facultyhome.html",{
        "role":role,
        "emailid":emailid,
        "fullname":user.fullname,
        "mobile":user.mobile
    })

def viewtask(request):
    if request.method == "GET":
        fullname = request.session.get("fullname")
        s = """SELECT b.assignmentno,b.assigntitle,a.taskdate,a.taskno,b.status,b.assignfile
          FROM adminapp_taskassign as a
          INNER JOIN studentapp_mstassignment as b
          ON a.assignmentno_id=b.assignmentno
          WHERE b.status=2 AND a.facultyname='Hemant Sharma'"""
        res=mstassignment.objects.raw(s)
        return render(request,"viewtask.html",{"res":res})
    
def facultyprofile(request):
   if request.method=="GET":
      emailid=request.session.get("emailid")
      result=mstuser.objects.filter(emailid=emailid)
      return render(request,"facultyprofile.html",{"result":result})
   else:
      sno=request.POST.get("sno")
      fullname=request.POST.get("fullname")
      mobile=request.POST.get("mobile")
      pwd=request.POST.get("pwd")
      mstuser.objects.filter(sno=sno).update(fullname=fullname,mobile=mobile,pwd=pwd)
      #req save
      return redirect("/facultyhome/facultyprofile/")

def facultylogout(request):
   # del request.session["emailid"]
   # del request.session["fullname"]
   # del request.session["role"]
   logout(request)
   return redirect("/")

def selecttask(request):
  if(request.method=="GET"):
    #get assignment no. by query string 
    assignno=request.GET.get("assignno")
    print(assignno)
    s="""select a.taskno,b.assignmentno,b.assigntitle,a.taskdate,a.taskno,b.status,b.assignfile
    from adminapp_taskassign as a
    inner join studentapp_mstassignment as b on a.assignmentno_id=b.assignmentno
    where b.status=2 and a.assignmentno_id="""+assignno
    print(s)
    res=mstassignment.objects.raw(s)
    print(res)
    return render(request,"selecttask.html",{"res":res})
  else:
    #fetch from query string
    assignmentno=request.POST.get("assignmentno")
    facultyemail=request.session.get("emailid")    
     #for file uploading .................................
    solutionfile=request.FILES["solutionfile"]
    fs=FileSystemStorage()
    solutionfile=fs.save(solutionfile.name,solutionfile)  
    #....................................................  
    print(assignmentno,facultyemail,solutionfile)
    res=trnassignment.objects.filter(assignmentno_id=assignmentno).update(solutionfile=solutionfile,facultyemail=facultyemail,workstatus='Completed')
    print(type(res))
    print(res)
    #for update student status................................
    res1=mstassignment.objects.filter(assignmentno=assignmentno).update(status=3)
    print(res1)
    #..........................................................
    return redirect("/facultyhome/viewtask/")

