from django.db import models
from django.utils import timezone
from datetime import datetime

"""Database tables"""

class Institution(models.Model):
    name = models.CharField(max_length=255)
    country = models.CharField(null = True, max_length = 255)

    def __str__(self):
        return self.name

# math, elective etc
class CourseType(models.Model):
    name = models.CharField(max_length=255)
    def __str__(self):
        return self.name
    

class Course(models.Model):
    name = models.CharField(max_length=255)
    type = models.ForeignKey(CourseType, on_delete=models.CASCADE, null=True)
    country = models.CharField(max_length=255, null = True)

    def __str__(self):
        return self.name

class Student(models.Model):
    
    test = models.ForeignKey('Test', on_delete=models.CASCADE, related_name='students')
                                                                    
    institution = models.ForeignKey(Institution, on_delete=models.CASCADE, null = True)  
    graduate_year = models.CharField(max_length=255, null = True)  

    

    university_experience = models.BooleanField(null = True)  
    outside_experience = models.BooleanField(null=True)
    difficulty = models.CharField(max_length=100,null=True, blank=True)
    courses = models.ManyToManyField(Course, related_name='students')  
    

    def __str__(self):
        return f"Institution: {self.institution.name}, Graduate Year: {self.graduate_year}"

class Score(models.Model):
    student = models.ForeignKey('Student',on_delete=models.CASCADE)
    topic = models.ForeignKey('Topic', on_delete = models.CASCADE)
    score = models.FloatField()
    
class Topic(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Test(models.Model):
    #TODO set appropriate default
    year = models.IntegerField(default = 2023)  

    def __str__(self):
        return f"({self.year})"  

class Task(models.Model):
    title = models.CharField(max_length=100)
    topic = models.ForeignKey(Topic,on_delete = models.CASCADE)
    score = models.FloatField() 
    correct_answer = models.TextField()
    test = models.ForeignKey(Test, on_delete=models.CASCADE)

    def __str__(self):
        return self.question_text

class StudentAnswer(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    answer = models.TextField(null = True)