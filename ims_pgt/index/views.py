from django.shortcuts import render,get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.contrib.auth.models import User
from django.conf import settings
from . serializer import *
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from django.db.models import Q
from django.contrib.auth import get_user_model

User = get_user_model()
# Create your views here.



class RegisterView(APIView):
    permission_classes = []

    def post(self, request):
        _data = request.data
        serializer = RegisterSerializer(data=_data)
        if not serializer.is_valid():
            return Response({'message': 'error'}, status=400)
        
        serializer.save()

        return Response({
            "success": True,
            "data": serializer.data,
        },status=status.HTTP_201_CREATED)


class UserListView(APIView):
    permission_classes = []

    def get(self, request, role, format=None):
        users = CustomUser.objects.filter(role=role)
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = request.user
        serializer = UserSerializer(user)
        return Response(serializer.data)





class LoginAPI(APIView):
    permission_classes = []

    def post(self, request):
        _data = request.data
        serializer = LoginSerializer(data=_data)

        if not serializer.is_valid():
            return Response({'message': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=serializer.data['username'], password=serializer.data['password'])

        if not user:
            return Response({'message': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        
        token, _ = Token.objects.get_or_create(user=user)

        # Return role as well
        return Response({
            'message': 'Login successful',
            'token': str(token),
            'role': user.role  # Add the user's role here
        }, status=status.HTTP_200_OK)
    
    
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            token = Token.objects.get(user=request.user)
            token.delete()  # Delete the token, logging out the user
            return Response({"message": "Successfully logged out."}, status=200)
        except Token.DoesNotExist:
            return Response({"error": "Token not found."}, status=400)

class CourseListCreateAPIView(APIView):
    permission_classes = []
    def get(self, request, format=None):
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CourseDetailAPIView(APIView):
    permission_classes = []
    def get_object(self, pk):
        try:
            return Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return None

    def get(self, request, pk, format=None):
        course = self.get_object(pk)
        if course is None:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseSerializer(course)
        return Response(serializer.data)

    def put(self, request, pk, format=None):
        course = self.get_object(pk)
        if course is None:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CourseSerializer(course, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        course = self.get_object(pk)
        if course is None:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        course.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class SubjectListCreateAPIView(APIView):
    permission_classes = []
    def get(self, request, format=None):
        subjects = Subject.objects.all()
        serializer = SubjectSerializer(subjects, many=True)
        return Response(serializer.data)

    def post(self, request,id):
        serializer = SubjectSerializer(data=request.data)
        course = Course.objects.get(id=id)
        if serializer.is_valid():
            serializer.save(course=course)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SubjectDetailAPIView(APIView):
    permission_classes = []
    def get_object(self, pk):
        try:
            return Subject.objects.get(pk=pk)
        except Subject.DoesNotExist:
            return None

    def get(self, request, pk, format=None):
        subject = self.get_object(pk)
        if subject is None:
            return Response({"error": "Subject not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = SubjectSerializer(subject)
        return Response(serializer.data)

    def put(self, request, pk, format=None):
        subject = self.get_object(pk)
        if subject is None:
            return Response({"error": "Subject not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = SubjectSerializer(subject, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, format=None):
        subject = self.get_object(pk)
        if subject is None:
            return Response({"error": "Subject not found"}, status=status.HTTP_404_NOT_FOUND)
        subject.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class BatchCreateView(APIView):
    permission_classes = []
    def get(self,request,format=None):
        batches = Batch.objects.all()
        serializer =BatchSerializer(batches,many=True)
        return Response(serializer.data)
    

    def post(self,request,format=None):
        serializer = BatchSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class BatchDetailView(APIView):
    permission_classes = []
    def get(self,request,id,format=None):
        batch = get_object_or_404(Batch,id=id)
        serializer = BatchSerializer(batch)
        return Response(serializer.data)
    
    def put(self,request,id,format=None):
        batch = get_object_or_404(Batch,id=id)
        serializer = BatchSerializer(batch,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    
    def delete(self,request,id,format=None):
        batch = get_object_or_404(Batch,id=id)
        batch.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class CourseListAPIView(APIView):
    permission_classes = []

    def get(self, request, format=None):
        courses = Course.objects.all()
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

class BatchListAPIView(APIView):
    permission_classes = []

    def get(self, request, format=None):
        batches = Batch.objects.all()
        serializer = BatchSerializer(batches, many=True)
        return Response(serializer.data)

from rest_framework import generics
class CourseBatchesView(generics.ListAPIView):
    serializer_class = BatchSerializer

    def get_queryset(self):
        course_id = self.kwargs['course_id']
        return Batch.objects.filter(course_id=course_id)