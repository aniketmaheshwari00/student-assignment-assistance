from django.shortcuts import render,redirect
from django.contrib.auth import logout
from django.core.files.storage import FileSystemStorage
import datetime
from  . import models
from myproject1.models import mstuser
from adminapp.models import trnassignment
from studentapp.models import mstassignment

#For payment Gateway --------------------------------
import razorpay
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
client = razorpay.Client(
    auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
)
#----------------------------------------------------


# Create your views here.
def studenthome(request):

    role=request.session.get("role")
    emailid=request.session.get("emailid")

    user=mstuser.objects.get(emailid=emailid)

    return render(request,"studenthome.html",{
        "role":role,
        "emailid":emailid,
        "fullname":user.fullname,
        "mobile":user.mobile
    })

def studentlogout(request):
    logout(request)
    return redirect("/")

def addassignment(request):
    if request.method=="GET":
        return render(request,"addassignment.html")
    else:
        #for fetch sno. data from session----------------------
        sno=request.session.get("sno")
        #---------------------------
        assigntitle=request.POST.get("assigntitle")
        #for file uploading.........................
        assignfile=request.FILES["assignfile"]
        fs=FileSystemStorage()
        assignfile=fs.save(assignfile.name,assignfile)
        #...................
        x=datetime.datetime.now()
        submitdate=x.strftime("%Y-%m-%d %H:%M:%S %p")
        emailid=request.session.get("emailid")
        remark=request.POST.get("remark")
        targetdate=request.POST.get("targetdate")
        status=1 #1 for new assignment
        obj=models.mstassignment(assigntitle=assigntitle,assignfile=assignfile,submitdate=submitdate,emailid=emailid,remark=remark,
                                 targetdate=targetdate,status=status,sno_id=sno)
        obj.save()
        return render(request,"addassignment.html",{"msg":"Assignment Submitted Successfully"})
    
def studentprofile(request):
   if request.method=="GET":
      emailid=request.session.get("emailid")
      result=mstuser.objects.filter(emailid=emailid)
      return render(request,"studentprofile.html",{"result":result})
   else:
      sno=request.POST.get("sno")
      fullname=request.POST.get("fullname")
      mobile=request.POST.get("mobile")
      pwd=request.POST.get("pwd")
      mstuser.objects.filter(sno=sno).update(fullname=fullname,mobile=mobile,pwd=pwd)
      #req save
      return redirect("/studenthome/studentprofile/")
   
#date 18feb2026
#for new assignment approve/rejection

def assignmentlist2(request): 
  if request.method=="GET" :
   emailid=request.session.get("emailid")
   strsql="""select a.assignmentno,a.assigntitle,a.emailid,b.charges,b.approvereject,b.remark
   from studentapp_mstassignment as a 
   inner join adminapp_trnassignment as b on a.assignmentno=b.assignmentno_id
   where b.paymentstatus=0 and a.emailid="""+'emailid' 
   print(strsql)
   res=mstassignment.objects.raw(strsql)
   return render(request,"assignmentlist2.html",{"res":res})


def createpayment(request):
    #for fetch data from query string ...................
    assignmentno=request.GET.get("assignmentno")
    charges=request.GET.get("charges")
    #.................................................
    assignment = mstassignment.objects.get(assignmentno=assignmentno)
    #update paymentstatus ..........................................
    obj1=trnassignment.objects.filter(assignmentno=assignmentno).update(paymentstatus=1)
    #...............................................................

    charges = int(charges)  # example amount

    order_amount = charges * 100
    order_currency = "INR"

    order = client.order.create({
        "amount": order_amount,
        "currency": order_currency,
        "payment_capture": 1
    })

    models.payment1.objects.create(
        assignmentno=assignment,
        charges=charges,
        razorpay_order_id=order["id"]
    )

    return render(request, "createpayment.html", {
        "assignment": assignment,
        "charges": charges,
        "order_id": order["id"],
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "amount": order_amount
    })

@csrf_exempt
def success(request):
    if request.method == "POST":
        payment_id = request.POST.get("razorpay_payment_id")
        order_id = request.POST.get("razorpay_order_id")
        signature = request.POST.get("razorpay_signature")

        pay = models.payment1.objects.get(razorpay_order_id=order_id)
        pay.razorpay_payment_id = payment_id
        pay.razorpay_signature = signature
        pay.status = 1
        pay.save()
       
        return render(request, "success.html")

def paymenthistory(request):

    emailid=request.session.get("emailid")

    strsql="""
    SELECT p.paymentno,
    a.assignmentno,
    a.assigntitle,
    p.charges,
    p.paymentdate
    FROM studentapp_payment1 p
    INNER JOIN studentapp_mstassignment a
    ON p.assignmentno_id=a.assignmentno
    WHERE a.emailid='"""+emailid+"""'
    """

    res=models.payment1.objects.raw(strsql)

    return render(request,"paymenthistory.html",{"res":res})   

def sendassignmentlist1(request):
   emailid=request.session.get("emailid")
   s="""select a.assignmentno,a.assigntitle,a.emailid,b.facultyemail,b.senddate,b.solutionfile
   from studentapp_mstassignment as a 
   inner join adminapp_trnassignment as b on a.assignmentno=b.assignmentno_id
   where b.sendstatus=1 and a.emailid="""+'emailid'
   print(s)
   res=mstassignment.objects.raw(s)
   return render(request,"sendassignmentlist1.html",{"res":res})




    