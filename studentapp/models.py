from django.db import models
from myproject1.models import mstuser

# Create your models here.

class mstassignment(models.Model):
    sno=models.ForeignKey(mstuser,on_delete=models.CASCADE)#student
    assignmentno=models.AutoField(primary_key=True)
    assigntitle=models.CharField(max_length=25)
    assignfile=models.CharField(max_length=40)
    submitdate=models.CharField(max_length=40)
    emailid=models.CharField(max_length=45)
    remark=models.CharField(max_length=100)
    targetdate=models.DateField()
    status=models.IntegerField()

class payment1(models.Model):
    paymentno = models.AutoField(primary_key=True)
    assignmentno = models.ForeignKey(mstassignment, on_delete=models.CASCADE)
    paymentdate = models.DateTimeField(auto_now_add=True)
    charges = models.IntegerField()
    razorpay_order_id = models.CharField(max_length=100)
    razorpay_payment_id = models.CharField(max_length=100, blank=True)
    razorpay_signature = models.CharField(max_length=200, blank=True)
    status = models.IntegerField(default=0)  # 0=pending, 1=success       