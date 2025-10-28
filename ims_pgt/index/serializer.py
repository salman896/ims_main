from rest_framework import serializers
from .models import *
from django.contrib.auth import get_user_model
from mentors.serializer import*

User = get_user_model()
from rest_framework import serializers

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    role = serializers.CharField()

    def validate(self, data):
        if data['username']:
            if User.objects.filter(username=data['username']).exists():
                raise serializers.ValidationError('Username already exists')
            if User.objects.filter(email=data['email']).exists():
                raise serializers.ValidationError('Email already exists')
        return data

    def create(self, validated_data):
        user = User.objects.create(
            username=validated_data['username'],
            email=validated_data['email'],
            role=validated_data['role']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user  # ✅ return user instance, not just data

    def to_representation(self, instance):
        return {
            "id": instance.id,
            "username": instance.username,
            "email": instance.email,
            "role": instance.role,
        }

    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'role','id']

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['name','description']

class CourseSerializer(serializers.ModelSerializer):
    # Nested serializer to include related subjects
    subjects = SubjectSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = '__all__'

class BatchSerializer(serializers.ModelSerializer):

    course_name = serializers.ReadOnlyField(source='course.name')

    class Meta:
        model = Batch
        fields = '__all__'