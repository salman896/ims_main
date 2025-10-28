from django.db import models
from django.conf import settings  # To use the custom User model
from index.models import *
from django.contrib.auth import get_user_model
from students.models import *
User = get_user_model() 
# Create your models here.


class Mentor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Additional Fields
    first_name = models.CharField(max_length=30,null=True)
    last_name = models.CharField(max_length=30,null=True)
    bio = models.TextField(null=True, blank=True)
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    years_of_experience = models.PositiveIntegerField(default=0)
    profile_picture = models.ImageField(upload_to='mentor_profiles/', null=True, blank=True)
    is_active = models.BooleanField(default=True)

    # Many-to-Many relationship with Batch
    

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class MentorBatch(models.Model):
    mentor = models.ForeignKey(Mentor, on_delete=models.CASCADE, related_name='mentor_batches')
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE, related_name='batch_mentors')

    def __str__(self):
        return f"{self.mentor.user.username} - {self.batch.batch_name}"

class Expertise(models.Model):
    name = models.CharField(max_length=255)  # The area of expertise
    mentor = models.ForeignKey(Mentor, on_delete=models.CASCADE, related_name='expertises')  # Foreign key to Mentor

    def __str__(self):
        return f"{self.name} - {self.mentor.user.username}"

class Qualification(models.Model):
    title = models.CharField(max_length=255)  # Title of the qualification
    mentor = models.ForeignKey(Mentor, on_delete=models.CASCADE,null=True)


    def __str__(self):
        return f"{self.title} "
    

class AttendanceRecord(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=[('Present','Present'), ('Absent','Absent')]) 

    class Meta:
        unique_together = ('student','batch','date')
        verbose_name = 'Attendance Record'
        verbose_name_plural = 'Attendance Records' 

    def __str__(self):
        return f"{self.student.full_name} - {self.batch.course} - {self.date} - {self.status}"



class Exam(models.Model):
    mentor = models.ForeignKey(Mentor, on_delete=models.CASCADE, related_name='exams')
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE, related_name='exams')
    title = models.CharField(max_length=255)
    date = models.DateField()
    duration = models.DurationField()  # For example, 2 hours
    total_marks = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.title} - {self.batch.batch_name} on {self.date}"
    

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    batch = models.ForeignKey(Batch, on_delete=models.SET_NULL, null=True, blank=True)
    assigned_students = models.ManyToManyField('students.StudentProfile', related_name='tasks')
    
    def __str__(self):
        return self.title
    


    
class TaskEvaluation(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    marks = models.IntegerField(null=True, blank=True)  
    remarks = models.TextField(null=True, blank=True)  
    progression = models.CharField(
        max_length=20,
        choices=[
            ('not_started', 'Not Started'),
            ('in_progress', 'In Progress'),
            ('completed', 'Completed'),
        ],
        default='not_started'
    )
    evaluated_at = models.DateTimeField(auto_now=True)

    

class Project(models.Model):
    PROJECT_TYPES = [
        ('mini', 'Mini Project'),
        ('main', 'Main Project'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    project_type = models.CharField(max_length=10, choices=PROJECT_TYPES)
    total_marks = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.title} - {self.project_type}"
    
    