from django.db import models
#for add foreign key
from myproject1.models import mstuser
from studentapp.models import mstassignment
#data dictionary for assignment transaction
# Create your models here.

class trnassignment(models.Model):
    sno=models.ForeignKey(mstuser,on_delete=models.CASCADE)#student
    assignmentno=models.ForeignKey(mstassignment,on_delete=models.CASCADE)#assignment
    transactionno=models.AutoField(primary_key=True)
    studentemail=models.CharField(max_length=45)
    approvereject=models.CharField(max_length=20)
    remark=models.CharField(max_length=100)
    charges=models.IntegerField()
    facultyemail=models.CharField(max_length=45)
    assigndatetime=models.CharField(max_length=40)
    solutionfile=models.CharField(max_length=40)
    senddate=models.CharField(max_length=40)
    workstatus=models.CharField(max_length=20)
    paymentstatus=models.IntegerField()
    sendstatus=models.IntegerField()

class taskassign(models.Model):
    assignmentno=models.ForeignKey(mstassignment,on_delete=models.CASCADE)#assignment
    taskno=models.AutoField(primary_key=True)
    facultyname=models.CharField(max_length=25)
    taskdate=models.DateField()

