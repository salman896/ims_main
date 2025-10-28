from rest_framework import serializers
from .models import *
from django.contrib.auth import get_user_model
from mentors.serializer import *
User = get_user_model()
from rest_framework import serializers
from index.serializer import BatchSerializer
from mentors.serializer import*


class StudentSerializer(serializers.ModelSerializer):
    # course = CourseSerializer()
    batch = BatchSerializer()    
    tasks = TaskSerializer(many=True, read_only=True)

    class Meta:
        model = StudentProfile
        fields = ['id', 'full_name', 'date_of_birth', 'address','phone_number','batch','tasks']
        # fields = ['id', 'full_name', 'date_of_birth', 'address', 'phone_number', 'batch']


class EnrollmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Enrollment
        fields = '__all__'


class ExamAttendanceSerializer(serializers.ModelSerializer):
    exam = ExamSerializer(read_only=True)
    student = StudentSerializer(read_only=True)

    class Meta:
        model = ExamAttendance
        fields = ['id', 'exam', 'student', 'attended']


class ExamResultSerializer(serializers.ModelSerializer):
    exam = ExamSerializer(read_only=True)
    student = StudentSerializer(read_only=True)

    class Meta:
        model = ExamResult
        fields = ['id', 'exam', 'student', 'marks_obtained']


class BatchProjectAssignmentSerializer(serializers.ModelSerializer):
    project = ProjectSerializer(read_only=True)
    batch = BactsSerializer(read_only=True)
    class Meta:

        model = BatchProjectAssignment
        fields = ['id', 'project', 'batch', 'assigned_date', 'submission_deadline', 'status']

class StudentProjectAssignmentSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    project = ProjectSerializer(read_only=True)
    class Meta:
        model = StudentProjectAssignment
        fields = ['id', 'project', 'student', 'assigned_date', 'submission_deadline', 'status']

class StudentProjectAssignmentSerializer2(serializers.ModelSerializer):
    class Meta:
        model = StudentProjectAssignment
        fields = ['id', 'project', 'student', 'assigned_date', 'submission_deadline', 'status','marks_obtained']



class BatchProjectEvaluationStageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatchProjectEvaluationStage
        fields = '__all__'

class StudentProjectEvaluationStageSerializer(serializers.ModelSerializer):

    student_project_assignment = StudentProjectAssignmentSerializer(read_only = True)
    class Meta:
        model = StudentProjectEvaluationStage
        fields = ['id', 'student_project_assignment', 'evaluation_date', 'progress', 'remarks', 'submission_details']

class BatchProjectEvaluationStageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BatchProjectEvaluationStage
        fields = ['id', 'batch_project_assignment', 'evaluation_date']



class StudentProjectEvaluationStageSerializer2(serializers.ModelSerializer):
    class Meta:
        model = StudentProjectEvaluationStage
        fields = ['id','evaluation_date']


# class StudentProjectEvaluationStageSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = StudentProjectEvaluationStage
#         fields = ['id', 'student_project_assignment', 'evaluation_date', 'progress', 'remarks', 'submission_details']



class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentProfile
        fields = ['id', 'full_name']  # Include any fields you need

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ['id', 'title']  # Include any fields you need



class StudentProjectEvaluationStageSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentProjectEvaluationStage
        fields = ['id', 'student_project_assignment', 'evaluation_date', 'progress', 'remarks', 'submission_details']