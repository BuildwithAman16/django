from django.db import models

# Create your models here.

class Student(models.Model):
    name=models.CharField(max_length=200)
    rollno=models.CharField(max_length=15,unique=True)
    st_class=models.CharField(max_length=50)
    marks=models.IntegerField(default=0)
    profile=models.TextField(blank=True,null=True)
    doj=models.DateField()

    def __str__(self):
        return self.name

