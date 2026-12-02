from django.db import models

# Create your models here.

class CourseChoices(models.TextChoices):

    CSE = 'cse','Computer Science Engineering'

    MECH = 'mech','Mechanical Engineering'

    CIVIL = 'civil','Civil Engineering'

    EEE = 'eee','Electrical and Electronics Engineering'

class Student(models.Model):

    name = models.CharField(max_length=15,null=False)
    roll_number = models.IntegerField(null=False)
    course = models.CharField(max_length=40,null=False,choices=CourseChoices.choices)
    age = models.IntegerField(null=False)
    place = models.CharField(max_length=20,null=False)

    class Meta :
            
            verbose_name = 'User'
            
            verbose_name_plural = 'User'