from django.db import models

# Create your models here.
class Courses(models.Model):
    cname = models.CharField(max_length=100)
    cprice = models.IntegerField()
    def __str__(self):
        return self.cname
class Student(models.Model):
    st_name=models.CharField(max_length=255)
    address=models.CharField(max_length=255)
    age = models.IntegerField(null=True,blank=True)
    sdate = models.DateField()
    courseID=models.ForeignKey(Courses,on_delete=models.CASCADE,null=True)
    def __str__(self):
        return self.st_name