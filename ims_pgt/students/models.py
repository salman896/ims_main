from django.db import models
from django.conf import settings
from index.models import *
# from mentors.models import Project
# from mentors.models import Exam


# Create your models here.



class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE,null=True)
    
    def __str__(self):
        return self.full_name
    


class Enrollment(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE, related_name='enrollments')
    enrollment_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[('active', 'Active'), ('completed', 'Completed'), ('dropped', 'Dropped')])

    def __str__(self):
        return f"{self.student} enrolled in {self.course } ({self.batch.batch_name})"
    
class ExamAttendance(models.Model):
    exam = models.ForeignKey('mentors.Exam', on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='exam_attendances')
    attended = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student.full_name} - {self.exam.title} Attendance"
    

class ExamResult(models.Model):
    exam = models.ForeignKey('mentors.Exam', on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='exam_results')
    marks_obtained = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.student.full_name} - {self.exam.title} Result"
    
class BatchProjectAssignment(models.Model):
    project = models.ForeignKey('mentors.Project', on_delete=models.CASCADE)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE, related_name='batch_projects')
    assigned_date = models.DateField(auto_now_add=True)
    submission_deadline = models.DateTimeField() 
    status = models.CharField(max_length=50, default='assigned')  

    def __str__(self):
        return f"{self.project.title} - {self.batch.batch_name} Batch Assignment"


class StudentProjectAssignment(models.Model):
    project = models.ForeignKey('mentors.Project', on_delete=models.CASCADE,null=True)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='student_projects',null=True)
    assigned_date = models.DateField(auto_now_add=True,null=True)
    submission_deadline = models.DateTimeField(null=True)  # Deadline for project submission
    status = models.CharField(max_length=50, default='assigned',null=True)  # E.g., 'assigned', 'in_progress', 'completed'
    marks_obtained = models.PositiveIntegerField(null=True, blank=True)  # Field to store the marks obtained

    def __str__(self):
        return f"{self.project.title} - {self.student.full_name} Student Assignment"
    


class BatchProjectEvaluationStage(models.Model):
    batch_project_assignment = models.ForeignKey(BatchProjectAssignment, on_delete=models.CASCADE, related_name='evaluation_stages',null=True)
    evaluation_date = models.DateTimeField(default=timezone.now,null=True)  # Date of evaluation
    progress = models.CharField(max_length=255,null=True)  # Description of progress made
    remarks = models.TextField(null=True, blank=True)  # Mentor's remarks
    submission_details = models.TextField(null=True, blank=True)  # Details on what was submitted

    def __str__(self):
        return f"Batch Evaluation for {self.batch_project_assignment} on {self.evaluation_date}"
    

class StudentProjectEvaluationStage(models.Model):
    student_project_assignment = models.ForeignKey(StudentProjectAssignment, on_delete=models.CASCADE,null=True)
    evaluation_date = models.DateTimeField(default=timezone.now,null=True)  # Date of evaluation
    progress = models.CharField(max_length=255,null=True)  # Description of progress made
    remarks = models.TextField(null=True, blank=True)  # Mentor's remarks
    submission_details = models.TextField(null=True, blank=True)  # Details on what was submitted

    def __str__(self):
        return f"Student Evaluation for {self.student_project_assignment} on {self.evaluation_date}"
