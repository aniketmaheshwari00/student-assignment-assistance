from django.db import models

#DATA DICTIONARY
#sno,fullname,mobile,pwd,qualification,skills,experience
#role-admin/faculty/student
#table schema/table structure
class mstuser(models.Model):
    sno=models.AutoField(primary_key=True)
    fullname=models.CharField(max_length=25)
    mobile=models.BigIntegerField()
    qualification=models.CharField(max_length=20)
    skills=models.CharField(max_length=40)
    experience=models.CharField(max_length=20)
    emailid=models.CharField(max_length=45)
    pwd=models.CharField(max_length=13)
    role=models.CharField(max_length=13)
    #default value 0-0 indicates in-active member
    status=models.IntegerField()
    info=models.CharField(max_length=30)

#Create database projectdbnew
#python manage.py makemigrations myproject1
#python manage.py migrate    
