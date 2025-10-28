from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from .models import *
from index.models import *
from .serializer import*
from students.models import *
from django.shortcuts import get_object_or_404
import logging
from rest_framework.exceptions import NotFound


logger = logging.getLogger(__name__)


class MentorRegisterView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = MentorRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'User and mentor created successfully'}, status=201)
        return Response({'errors': serializer.errors}, status=400)

class MentorListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):
        mentors = Mentor.objects.all()
        serializer = MentorSerializer(mentors, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        serializer = MentorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class MentorProfile(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self,request):

        mentor = Mentor.objects.filter(user= request.user)
        serializer = MentorSerializer(mentor,many=True)
        return Response(serializer.data)

class MentorDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get_object(self, pk):
        try:
            return Mentor.objects.get(pk=pk)
        except Mentor.DoesNotExist:
            return None

    def get(self, request, pk):
        mentor = self.get_object(pk)
        if mentor is not None:
            serializer = MentorSerializer(mentor)
            return Response(serializer.data)
        return Response({'error': 'Mentor not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        mentor = self.get_object(pk)
        if mentor is not None:
            serializer = MentorSerializer(mentor, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Mentor not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        mentor = self.get_object(pk)
        if mentor is not None:
            mentor.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({'error': 'Mentor not found'}, status=status.HTTP_404_NOT_FOUND)

class MentorBatchListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):
        mentor_batches = MentorBatch.objects.all()
        serializer = MentorBatchSerializer(mentor_batches, many=True)
        return Response(serializer.data)
    
# class MentorBatchCreateAPIView(APIView):
#     permission_classes = [IsAuthenticated]
#     authentication_classes = [TokenAuthentication]

#     def post(self, request,batch_id,mentor_id):
#         batch = Batch.objects.get(id=batch_id)
#         mentor = Mentor.objects.get(id=mentor_id)
#         serializer = MentorBatchSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(batch=batch,mentor=mentor)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MentorBatchCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def post(self, request, batch_id, mentor_id):
        try:
            batch = Batch.objects.get(id=batch_id)
            mentor = Mentor.objects.get(id=mentor_id)
        except Batch.DoesNotExist:
            return Response({"error": "Batch not found"}, status=status.HTTP_404_NOT_FOUND)
        except Mentor.DoesNotExist:
            return Response({"error": "Mentor not found"}, status=status.HTTP_404_NOT_FOUND)

        data = {
            'mentor': mentor.id,  # Use mentor ID in the serializer's data
            'batch': batch.id     # Use batch ID in the serializer's data
        }

        serializer = MentorBatchSerializer(data=data)
        if serializer.is_valid():
            serializer.save()  # Serializer now handles mentor and batch creation
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# views.py
class BatchMentorListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, batch_id):
        try:
            batch = Batch.objects.get(id=batch_id)
            mentors = batch.batch_mentors.all()
            serializer = MentorSerializer(mentors, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Batch.DoesNotExist:
            return Response({"detail": "Batch not found."}, status=status.HTTP_404_NOT_FOUND)


class MentorBatchDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get_object(self, pk):
        try:
            return MentorBatch.objects.get(pk=pk)
        except MentorBatch.DoesNotExist:
            return None

    def get(self, request, pk):
        mentor_batch = self.get_object(pk)
        if mentor_batch is not None:
            serializer = MentorBatchSerializer(mentor_batch)
            return Response(serializer.data)
        return Response({'error': 'MentorBatch not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        mentor_batch = self.get_object(pk)
        if mentor_batch is not None:
            serializer = MentorBatchSerializer(mentor_batch, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'MentorBatch not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        mentor_batch = self.get_object(pk)
        if mentor_batch is not None:
            mentor_batch.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({'error': 'MentorBatch not found'}, status=status.HTTP_404_NOT_FOUND)
    
class MentorBatchprofile(APIView):
    def get(self,request):
        men = Mentor.objects.get(user= request.user)
        mentor = MentorBatch.objects.filter(mentor=men)
        serializer = MentorBatchSerializer2(mentor,many=True)
        return Response(serializer.data)

class ExpertiseListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):
        expertises = Expertise.objects.all()
        serializer = ExpertiseSerializer(expertises, many=True)
        return Response(serializer.data)

class ExpertiseCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    def post(self, request,id):
        mentor = Mentor.objects.get(id=id)
        serializer = ExpertiseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(mentor=mentor)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ExpertiseDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get_object(self, pk):
        try:
            return Expertise.objects.get(pk=pk)
        except Expertise.DoesNotExist:
            return None

    def get(self, request, pk):
        expertise = self.get_object(pk)
        if expertise is not None:
            serializer = ExpertiseSerializer(expertise)
            return Response(serializer.data)
        return Response({'error': 'Expertise not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        expertise = self.get_object(pk)
        if expertise is not None:
            serializer = ExpertiseSerializer(expertise, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Expertise not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        expertise = self.get_object(pk)
        if expertise is not None:
            expertise.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({'error': 'Expertise not found'}, status=status.HTTP_404_NOT_FOUND)

class QualificationListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):
        qualifications = Qualification.objects.all()
        serializer = QualificationSerializer(qualifications, many=True)
        return Response(serializer.data)


class QualificationCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def post(self, request,id):
        mentor = Mentor.objects.get(id=id)
        serializer = QualificationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(mentor = mentor)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class QualificationDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get_object(self, pk):
        try:
            return Qualification.objects.get(pk=pk)
        except Qualification.DoesNotExist:
            return None

    def get(self, request, pk):
        qualification = self.get_object(pk)
        if qualification is not None:
            serializer = QualificationSerializer(qualification)
            return Response(serializer.data)
        return Response({'error': 'Qualification not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        qualification = self.get_object(pk)
        if qualification is not None:
            serializer = QualificationSerializer(qualification, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Qualification not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        qualification = self.get_object(pk)
        if qualification is not None:
            qualification.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({'error': 'Qualification not found'}, status=status.HTTP_404_NOT_FOUND)



# class AttendanceRecordCreate(APIView):
#     permission_classes = [IsAuthenticated]
#     authentication_classes = [TokenAuthentication]
#     def get(self,request,id=None):
#         if id:
#             try:
#                 record = AttendanceRecord.objects.get(id=id)
#                 serializer = AttendanceRecordSerializer(record)
#             except AttendanceRecord.DoesNotExist:
#                 return Response({"error": "Attendance record not found"}, status=status.HTTP_404_NOT_FOUND)
            
#         else:
#             record = AttendanceRecord.objects.all()
#             serializer = AttendanceRecordSerializer(record,many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    

#     def post(self,request):
#         serializer = AttendanceRecordSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

#     def put(self,request,id):
#         try:
#             record = AttendanceRecord.objects.get(id=id)
#         except AttendanceRecord.DoesNotExist:
#             return Response({"errors":"Attendance record not found"},status=status.HTTP_404_NOT_FOUND)
        
#         serializer = AttendanceRecordSerializer(record, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
#     def delete(self,request,id):
#         try:
#             record = AttendanceRecord.objects.get(id=id)
#             record.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         except AttendanceRecord.DoesNotExist:
#             return Response({"error": "Attendance record not found"},status=status.HTTP_404_NOT_FOUND)
        
class AttendanceView(APIView):
    def get(self, request, batch_id, date=None):
        # Get the batch
        batch = Batch.objects.get(id=batch_id)
        students = StudentProfile.objects.filter(batch=batch)

        # If a date is provided, filter by that date, otherwise return all records for the batch
        if date:
            attendance_records = AttendanceRecord.objects.filter(batch=batch, date=date).order_by('-date')
        else:
            attendance_records = AttendanceRecord.objects.filter(batch=batch).order_by('-date')

        attendance_data = {record.student.id: record.status for record in attendance_records}

        # Build response with student list and attendance status
        student_data = [
            {
                'id': student.id,
                'name': student.full_name,
                'attendance_status': attendance_data.get(student.id, 'Absent')  # Default to Absent
            }
            for student in students
        ]
        return Response(student_data, status=status.HTTP_200_OK)

    def post(self, request, batch_id, date):
        # Save attendance for students
        batch = Batch.objects.get(id=batch_id)
        for record in request.data:
            student = StudentProfile.objects.get(id=record['student_id'])
            attendance_record, created = AttendanceRecord.objects.get_or_create(
                student=student, batch=batch, date=date,
                defaults={'status': record['status']}
            )
            if not created:
                attendance_record.status = record['status']
                attendance_record.save()
        return Response({"message": "Attendance saved successfully"}, status=status.HTTP_201_CREATED)
    
class AttendanceListByBatchView(APIView):
    def get(self, request, batch_id):
        # Fetch attendance records filtered by batch ID and order by date
        attendance_records = AttendanceRecord.objects.filter(student__batch_id=batch_id).order_by('date')
        serializer = AttendanceRecordSerializer(attendance_records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class StudentAttandancePersonal(APIView):
    def get(self,request):
        pro = StudentProfile.objects.get(user=request.user)
        attandance = AttendanceRecord.objects.filter(student=pro)
        serializer = AttendanceRecordSerializer(attandance,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)


class ExamListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):
        # List all exams
        exams = Exam.objects.all()
        serializer = ExamSerializer(exams, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ExamCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def post(self, request,id):
        # Create a new exa
        batch = Batch.objects.get(id=id)
        serializer = ExamSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(mentor=request.user.mentor,batch=batch)  # Set the current user as the mentor
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request, id):
        try:
            exam = Exam.objects.get(id=id)
            serializer = ExamSerializer(exam)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exam.DoesNotExist:
            return Response({"error": "Exam not found."}, status=status.HTTP_404_NOT_FOUND)

class ExamDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get_object(self, pk):
        try:
            return Exam.objects.get(pk=pk)
        except Exam.DoesNotExist:
            return None

    def get(self, request, pk):
        # Retrieve a specific exam
        exam = self.get_object(pk)
        serializer = ExamSerializer(exam)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        # Update a specific exam
        exam = self.get_object(pk)
        serializer = ExamSerializer(exam, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        # Delete a specific exam
        exam = self.get_object(pk)
        exam.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class BatchExamsAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, batch_id):
        # Retrieve exams for a specific batch
        exams = Exam.objects.filter(batch_id=batch_id)
        serializer = ExamSerializer(exams, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



class TaskListView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    def get(self, request, *args, **kwargs):
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)    
    

class StudentTaskListView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, batch_id, *args, **kwargs):
        try:
            
            batch = Batch.objects.get(id=batch_id)
            tasks = Task.objects.filter(batch_id=batch_id)


            if tasks.exists():
                serializer = TaskSerializer(tasks, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                return Response({"message": "No tasks found for this batch."}, status=status.HTTP_404_NOT_FOUND)

        except Batch.DoesNotExist:
            return Response({"error": "Batch not found."}, status=status.HTTP_404_NOT_FOUND)

    
class TaskDetailView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, task_id, *args, **kwargs):
        try:
            task = Task.objects.get(id=task_id)
            serializer = TaskSerializer(task)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Task.DoesNotExist:
            return Response({"error": "Task not found."}, status=status.HTTP_404_NOT_FOUND)

class TaskCreateView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    def post(self, request, batch_id, *args, **kwargs):
        try:
            batch = Batch.objects.get(id=batch_id)
        except Batch.DoesNotExist:
            return Response({"error": "Batch not found."}, status=status.HTTP_404_NOT_FOUND)

        data = request.data.copy()
        data['batch'] = batch_id

        serializer = TaskSerializer(data=data)
        if serializer.is_valid():
            task = serializer.save()
            task.batch = batch
            task.save()

            
            students_in_batch = batch.students.all()
            task.assigned_students.set(students_in_batch)

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskUpdateView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    def put(self, request, task_id, *args, **kwargs):
        try:
            task = Task.objects.get(id=task_id)
        except Task.DoesNotExist:
            return Response({"error": "Task not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = TaskSerializer(task, data=request.data, partial=True) 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskDeleteView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def delete(self, request, task_id, *args, **kwargs):
        try:
            task = Task.objects.get(id=task_id)
            task.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Task.DoesNotExist:
            return Response({"error": "Task not found."}, status=status.HTTP_404_NOT_FOUND)
    
class ProjectListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):
        # List all projects
        projects = Project.objects.all()
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        # Create a new project
        serializer = ProjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class ProjectDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, pk):
        try:
            project = Project.objects.get(pk=pk)
            serializer = ProjectSerializer(project)
            return Response(serializer.data)
        except Project.DoesNotExist:
            return Response({"error": "Project not found."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        try:
            project = Project.objects.get(pk=pk)
            serializer = ProjectSerializer(project, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Project.DoesNotExist:
            return Response({"error": "Project not found."}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        try:
            project = Project.objects.get(pk=pk)
            project.delete()
            return Response({"message": "Project deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
        except Project.DoesNotExist:
            return Response({"error": "Project not found."}, status=status.HTTP_404_NOT_FOUND)
        


class TaskEvaluationView(APIView):
    def post(self, request, task_id, student_id):
        task = get_object_or_404(Task, id=task_id)
        student = get_object_or_404(StudentProfile, id=student_id)
        marks = request.data.get('marks')
        remarks = request.data.get('remarks')
        progression = request.data.get('progression', 'not_started') 

        evaluation, created = TaskEvaluation.objects.update_or_create(
            task=task, student=student,
            defaults={
                'marks': marks,
                'remarks': remarks,
                'progression': progression
            }
        )
        return Response({'success': 'Evaluation updated successfully!'}, status=200)


class TaskEvaluationDetailView(APIView):
    def get(self, request, task_id, student_id):
        try:
            evaluation = TaskEvaluation.objects.get(task_id=task_id, student_id=student_id)
        except TaskEvaluation.DoesNotExist:
            raise NotFound(detail="Task evaluation not found")

        serializer = TaskEvaluationSerializer(evaluation)
        return Response(serializer.data, status=200)
    

class EvaluatedStudentsListView(APIView):
    def get(self, request, task_id):
        evaluations = TaskEvaluation.objects.filter(task_id=task_id).select_related('student')
        evaluated_students = [
            {
                'id': evaluation.student.id,
                'full_name': evaluation.student.full_name,
            } for evaluation in evaluations
        ]
        return Response(evaluated_students)