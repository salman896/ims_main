from rest_framework import serializers
from .models import *
from index . models import *
from index . serializer import*
# from students.serializer import StudentSerializer as StudentDetailSerializer
from django.contrib.auth.models import User
from .models import Mentor, MentorBatch, Batch, Expertise, Qualification

from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Mentor, Batch, MentorBatch, Expertise, Qualification

class MentorRegisterSerializer(serializers.Serializer):
    # Only need user_id now
    user_id = serializers.IntegerField()

    # Mentor Fields
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    phone_number = serializers.CharField(required=False, allow_blank=True)
    bio = serializers.CharField(required=False, allow_blank=True)
    years_of_experience = serializers.IntegerField(required=False, default=0)
    is_active = serializers.BooleanField(default=True)
    profile_picture = serializers.ImageField(required=False, allow_null=True)

    # Related Data
    batch_ids = serializers.ListField(
        child=serializers.IntegerField(), required=False
    )
    expertises = serializers.ListField(
        child=serializers.CharField(), required=False
    )
    qualifications = serializers.ListField(
        child=serializers.CharField(), required=False
    )

    def create(self, validated_data):
        # Extract related data
        user_id = validated_data.pop('user_id')
        batch_ids = validated_data.pop('batch_ids', [])
        expertises = validated_data.pop('expertises', [])
        qualifications = validated_data.pop('qualifications', [])

        # Fetch user
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid user ID.")

        # Create mentor profile
        mentor = Mentor.objects.create(
            user=user,
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            phone_number=validated_data.get('phone_number', ''),
            bio=validated_data.get('bio', ''),
            years_of_experience=validated_data.get('years_of_experience', 0),
            profile_picture=validated_data.get('profile_picture'),
            is_active=validated_data.get('is_active', True),
        )

        # Add batches
        for batch_id in batch_ids:
            try:
                batch = Batch.objects.get(id=batch_id)
                MentorBatch.objects.create(mentor=mentor, batch=batch)
            except Batch.DoesNotExist:
                continue

        # Add expertises
        for name in expertises:
            if name.strip():
                Expertise.objects.create(mentor=mentor, name=name.strip())

        # Add qualifications
        for title in qualifications:
            if title.strip():
                Qualification.objects.create(mentor=mentor, title=title.strip())

        return mentor




class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email'] 

class BactsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Batch
        fields = '__all__'

class MentorSerializer(serializers.ModelSerializer):
    # mentor_batches = serializers.StringRelatedField(many=True)  # Using StringRelatedField to represent MentorBatch
    # expertises = serializers.StringRelatedField(many=True)  # Using StringRelatedField to represent Expertise
    # qualifications = serializers.StringRelatedField(many=True)  # Using StringRelatedField to represent Qualification
    user = UserSerializer(read_only=True)
    class Meta:
        model = Mentor
        fields = ['id', 'bio', 'phone_number', 'years_of_experience','user']

    

# class MentorBatchSerializer2(serializers.ModelSerializer):
#     mentor = MentorSerializer(read_only = True)
#     batch = BactsSerializer(read_only=True)


#     class Meta:
#         model = Mentor
#         fields = ['id','mentor','batch']

class MentorBatchSerializer2(serializers.ModelSerializer):
    mentor = MentorSerializer(read_only=True)
    batch = BactsSerializer(read_only=True)

    class Meta:
        model = MentorBatch
        fields = ['id', 'mentor', 'batch']

class MentorBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = MentorBatch
        fields = ['mentor', 'batch']

    def create(self, validated_data):
        # Explicitly handle the creation of the MentorBatch instance
        mentor = validated_data.get('mentor')
        batch = validated_data.get('batch')
        mentor_batch = MentorBatch.objects.create(mentor=mentor, batch=batch)
        return mentor_batch


class ExpertiseSerializer(serializers.ModelSerializer):

    mentor = MentorSerializer(read_only = True)
    class Meta:
        model = Expertise
        fields = ['id', 'name', 'mentor']

class QualificationSerializer(serializers.ModelSerializer):
    class Meta:
        mentor = MentorSerializer(read_only = True)
        model = Qualification
        fields = ['id', 'title','mentor']



class AttendanceRecordSerializer(serializers.ModelSerializer):
    student_name = serializers.SerializerMethodField()

    class Meta:
        model = AttendanceRecord
        fields = ['id', 'student_name', 'date', 'status']  # Add other fields as necessary

    def get_student_name(self, obj):
        return obj.student.full_name


class ExamSerializer(serializers.ModelSerializer):
    mentor = MentorSerializer(read_only=True)
    batch = BactsSerializer(read_only=True)
    class Meta:
        model = Exam
        fields = ['id', 'mentor', 'batch', 'title', 'date', 'duration', 'total_marks']


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'due_date', 'batch']

class TaskEvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskEvaluation
        fields = ['id', 'marks', 'remarks', 'progression', 'evaluated_at']


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__' 