from django.shortcuts import render
from django.shortcuts import render,get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.contrib.auth.models import User
from django.conf import settings
from .serializer import *
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from mentors.serializer import*
from django.db.models import Count,Q,Avg

# Create your views here.


# class StudentPrfleCreate(APIView):
#     permission_classes = []
#     def get(self,request):
#         profile = StudentProfile.objects.all()
#         serializer = StudentSerializer(profile,many=True)
#         return Response(serializer.data)
    
#     def post(self,request):
#         serializer = StudentSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

class StudentGetAll(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self,request):
        profile = StudentProfile.objects.all()
        serializer = StudentSerializer(profile, many=True)
        return Response(serializer.data)
    
class StudentGet(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, id):
       # user1 = get_object_or_404(StudentProfile, id=id) 
        profile = StudentProfile.objects.filter(id=id)
        serializer = StudentSerializer(profile, many=True)
        return Response(serializer.data)

class StudentCreateView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def post(self, request, user_id):
        # Ensure you have the correct model instance if needed
        user = get_object_or_404(User, id=user_id)  # This is if you need user details, otherwise skip this line

        # Assuming you have a related student model and serializer
        serializer = StudentSerializer(data=request.data)  # Initialize with request data, not user
        if serializer.is_valid():
            # Create and save the student instance
            student = serializer.save(user=user)  # Save user if there's a foreign key relation
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)





    
class StudentEdit(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def put(self, request, id):
        profile = get_object_or_404(StudentProfile, id=id)
        serializer = StudentSerializer(profile, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDelete(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]    
    def delete(self,request,id):
        profile = get_object_or_404(StudentProfile,id=id)
        profile.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)







class StudentPrfleCreate(APIView):
    permission_classes = []

    def get(self, request):
        profiles = StudentProfile.objects.all()
        serializer = StudentSerializer(profiles, many=True)
        return Response(serializer.data)

    def post(self, request):
        user_id = request.data.get('user')
        student_profile, created = StudentProfile.objects.get_or_create(user_id=user_id)
        if created:
            serializer = StudentSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'message': 'Profile already exists'}, status=status.HTTP_400_BAD_REQUEST)


class StudentPrfleDetail(APIView):
    permission_classes = []
    def get(self,request,id,format=None):
        profile = get_object_or_404(StudentProfile, id=id)
        serializer = StudentSerializer(profile)
        return Response(serializer.data)
    
    def put(self,request,id,format=None):
        profile = get_object_or_404(StudentProfile,id=id)
        serializer = StudentSerializer(profile, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,id,format=None):
        profile = get_object_or_404(StudentProfile,id=id)
        profile.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class StudentProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            student_profile = StudentProfile.objects.get(user=request.user)
            serializer = StudentSerializer(student_profile)
            return Response(serializer.data)
        except StudentProfile.DoesNotExist:
            return Response({"detail": "Profile not found."}, status=404)


class EnrollmentCreate(APIView):
    permission_classes = []
    def get(self,request):
        enrollment = Enrollment.objects.all()
        serializer = EnrollmentSerializer(enrollment, many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = EnrollmentSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class EnrollmentDetailView(APIView):
    permission_classes = []
    def get(self,request,id,format=None):
        enrollment = get_object_or_404(Enrollment,id=id)
        serializer = EnrollmentSerializer(enrollment)
        return Response(serializer.data)
    
    def put(self,request,id,format=None):
        enrollment = get_object_or_404(Enrollment,id=id)
        serializer = EnrollmentSerializer(enrollment, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,id,format=None):
        enrollment = get_object_or_404(Enrollment, id=id)
        enrollment.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



class ExamAttendanceCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def post(self, request, exam_id, student_id):
        exam = Exam.objects.get(id=exam_id)
        student = StudentProfile.objects.get(id=student_id)
        data = request.data
        serializer = ExamAttendanceSerializer(data=data)
        if serializer.is_valid():
            serializer.save(exam = exam,student = student)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class ExamAttendanceListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self,request):

        exam = ExamAttendance.objects.all()
        serializer = ExamAttendanceSerializer(exam,many=True)
        return Response(serializer.data)
    

class ExamAttendanceDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, exam_id, student_id):
        try:
            attendance = ExamAttendance.objects.get(exam_id=exam_id, student_id=student_id)
            serializer = ExamAttendanceSerializer(attendance)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except ExamAttendance.DoesNotExist:
            return Response({"error": "Attendance record not found."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, exam_id, student_id):
        try:
            attendance = ExamAttendance.objects.get(exam_id=exam_id, student_id=student_id)
            serializer = ExamAttendanceSerializer(attendance, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ExamAttendance.DoesNotExist:
            return Response({"error": "Attendance record not found."}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, exam_id, student_id):
        try:
            attendance = ExamAttendance.objects.get(exam_id=exam_id, student_id=student_id)
            attendance.delete()
            return Response({"message": "Attendance record deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
        except ExamAttendance.DoesNotExist:
            return Response({"error": "Attendance record not found."}, status=status.HTTP_404_NOT_FOUND)
        


class ExamResultCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def post(self, request, exam_id, student_id):
        exam = Exam.objects.get(id=exam_id)
        student = StudentProfile.objects.get(id=student_id)
        serializer = ExamResultSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(exam=exam, student=student)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ExamResultListAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):
        results = ExamResult.objects.all()
        serializer = ExamResultSerializer(results, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class ExamResultDetailAPIView2(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, exam_id, student_id):
        try:
            # Fetch the exam and student profiles
            exam = Exam.objects.get(id=exam_id)
            student = StudentProfile.objects.get(id=student_id)
            
            # Get the exam result for the specific student and exam
            exam_result = ExamResult.objects.get(exam=exam, student=student)
            serializer = ExamResultSerializer(exam_result)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        except ExamResult.DoesNotExist:
            return Response({'error': 'Exam result not found.'}, status=status.HTTP_404_NOT_FOUND)
        except Exam.DoesNotExist:
            return Response({'error': 'Exam not found.'}, status=status.HTTP_404_NOT_FOUND)
        except StudentProfile.DoesNotExist:
            return Response({'error': 'Student not found.'}, status=status.HTTP_404_NOT_FOUND)


class ExamResultDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def put(self, request, exam_id, student_id):
        try:
            result = ExamResult.objects.get(exam_id=exam_id, student_id=student_id)
            serializer = ExamResultSerializer(result, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except ExamResult.DoesNotExist:
            return Response({"error": "Result record not found."}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, exam_id, student_id):
        try:
            result = ExamResult.objects.get(exam_id=exam_id, student_id=student_id)
            result.delete()
            return Response({"message": "Result record deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
        except ExamResult.DoesNotExist:
            return Response({"error": "Result record not found."}, status=status.HTTP_404_NOT_FOUND)
        

class BatchProjectAssignmentCreateAPIView(APIView):
    def post(self, request, batch_id, project_id):
        try:
            batch = Batch.objects.get(id=batch_id)
            project = Project.objects.get(id=project_id)
        except (Batch.DoesNotExist, Project.DoesNotExist):
            return Response({"error": "Batch or Project not found."}, status=status.HTTP_404_NOT_FOUND)

        # Create the BatchProjectAssignment
        serializer = BatchProjectAssignmentSerializer(data=request.data)
        if serializer.is_valid():
            batch_project_assignment = serializer.save(batch=batch, project=project)

            # Assign the project to all students in the batch
            students_in_batch = StudentProfile.objects.filter(batch=batch)
            for student in students_in_batch:
                StudentProjectAssignment.objects.create(
                    project=project,
                    student=student,
                    submission_deadline=batch_project_assignment.submission_deadline,
                    status=batch_project_assignment.status
                )
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class BatchProjectAssignmentListAPIView(APIView):
    def get(self, request):
        try:
            assignments = StudentProjectAssignment.objects.all()
            serializer = StudentProjectAssignmentSerializer2(assignments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



# Student Project Assignment Views
class StudentProjectAssignmentCreateAPIView(APIView):
    def post(self, request, student_id, project_id):
        try:
            student = StudentProfile.objects.get(id=student_id)
            project = Project.objects.get(id=project_id)
        except (StudentProfile.DoesNotExist, Project.DoesNotExist):
            return Response({"error": "Student or Project not found."}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = StudentProjectAssignmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(student=student, project=project)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request, student_id):
        try:
            assignments = StudentProjectAssignment.objects.filter(student_id=student_id)
            serializer = StudentProjectAssignmentSerializer2(assignments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



    
    def put(self, request, student_id):
        try:
            assignment = StudentProjectAssignment.objects.get(id=student_id)
            serializer = StudentProjectAssignmentSerializer2(assignment, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except StudentProjectAssignment.DoesNotExist:
            return Response({"error": "Assignment not found."}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class StudentProjectAssignmentListAPIView(APIView):
    def get(self, request):
        try:
            assignments = StudentProjectAssignment.objects.all()
            serializer = StudentProjectAssignmentSerializer2(assignments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

class StudentProjectsView(APIView):
    def get(self, request, student_id):
        try:
            projects = Project.objects.filter(student_id=student_id)
            serializer = ProjectSerializer(projects, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            print(f"Error occurred: {e}")  # Log the error
            return Response({"detail": "An error occurred while fetching student projects."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    
class StudentBatch(APIView):
    def get(self,request,id):
        obj = Batch.objects.get(id=id)
        student = StudentProfile.objects.filter(batch = obj)
        serializer = StudentSerializer(student,many= True)
        return Response(serializer.data)


# Create a batch-wise evaluation stage
# class BatchProjectEvaluationStageCreateAPIView(APIView):
#     def post(self, request, batch_project_assignment_id):
#         try:
#             batch_project_assignment = BatchProjectAssignment.objects.get(id=batch_project_assignment_id)
#         except BatchProjectAssignment.DoesNotExist:
#             return Response({"error": "Batch Project Assignment not found."}, status=status.HTTP_404_NOT_FOUND)

#         serializer = BatchProjectEvaluationStageSerializer(data=request.data)
#         if serializer.is_valid():
#             batch_evaluation_stage = serializer.save(batch_project_assignment=batch_project_assignment)

#             # Automatically create student evaluation stages with just the date
#             students_in_batch = StudentProjectAssignment.objects.filter(
#                 project=batch_project_assignment.project,
#                 student__batch=batch_project_assignment.batch
#             )
#             for student_project_assignment in students_in_batch:
#                 StudentProjectEvaluationStage.objects.create(
#                     student_project_assignment=student_project_assignment,
#                     evaluation_date=batch_evaluation_stage.evaluation_date
#                 )

#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# # List all batch-wise evaluation stages
# class BatchProjectEvaluationStageListAPIView(APIView):
#     def get(self, request):
#         evaluations = BatchProjectEvaluationStage.objects.all()
#         serializer = BatchProjectEvaluationStageSerializer(evaluations, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)


# # Retrieve details of a specific batch-wise evaluation stage
# class BatchProjectEvaluationStageDetailAPIView(APIView):
#     def get(self, request, batch_project_evaluation_stage_id):
#         try:
#             evaluation_stage = BatchProjectEvaluationStage.objects.get(id=batch_project_evaluation_stage_id)
#             serializer = BatchProjectEvaluationStageSerializer(evaluation_stage)
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         except BatchProjectEvaluationStage.DoesNotExist:
#             return Response({"error": "Batch Project Evaluation Stage not found."}, status=status.HTTP_404_NOT_FOUND)


# # Delete a specific batch-wise evaluation stage
# class BatchProjectEvaluationStageDeleteAPIView(APIView):
#     def delete(self, request, batch_project_evaluation_stage_id):
#         try:
#             evaluation_stage = BatchProjectEvaluationStage.objects.get(id=batch_project_evaluation_stage_id)
#             evaluation_stage.delete()
#             return Response({"message": "Batch Project Evaluation Stage deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
#         except BatchProjectEvaluationStage.DoesNotExist:
#             return Response({"error": "Batch Project Evaluation Stage not found."}, status=status.HTTP_404_NOT_FOUND)


# # Create a student-wise evaluation stage
# class StudentProjectEvaluationStageCreateAPIView(APIView):
#     def post(self, request, student_project_assignment_id):
#         try:
#             student_project_assignment = StudentProjectAssignment.objects.get(id=student_project_assignment_id)
#         except StudentProjectAssignment.DoesNotExist:
#             return Response({"error": "Student Project Assignment not found."}, status=status.HTTP_404_NOT_FOUND)

#         serializer = StudentProjectEvaluationStageSerializer2(data=request.data)
#         if serializer.is_valid():
#             serializer.save(student_project_assignment=student_project_assignment)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# # List all student-wise evaluation stages
# class StudentProjectEvaluationStageListAPIView(APIView):
#     def get(self, request):
#         evaluations = StudentProjectEvaluationStage.objects.all()
#         serializer = StudentProjectEvaluationStageSerializer(evaluations, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)


# # Retrieve details of a specific student-wise evaluation stage
# class StudentProjectEvaluationStageDetailAPIView(APIView):
#     def get(self, request, student_project_evaluation_stage_id):
#         try:
#             evaluation_stage = StudentProjectEvaluationStage.objects.get(id=student_project_evaluation_stage_id)
#             serializer = StudentProjectEvaluationStageSerializer(evaluation_stage)
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         except StudentProjectEvaluationStage.DoesNotExist:
#             return Response({"error": "Student Project Evaluation Stage not found."}, status=status.HTTP_404_NOT_FOUND)
        
#     def put(self,request, student_project_evaluation_stage_id):

#         evaluation_stage = StudentProjectEvaluationStage.objects.get(id=student_project_evaluation_stage_id)
#         serializer = StudentProjectEvaluationStageSerializer(evaluation_stage,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors)


# Delete a specific student-wise evaluation stage
# class StudentProjectEvaluationStageDeleteAPIView(APIView):
#     def delete(self, request, student_project_evaluation_stage_id):
#         try:
#             evaluation_stage = StudentProjectEvaluationStage.objects.get(id=student_project_evaluation_stage_id)
#             evaluation_stage.delete()
#             return Response({"message": "Student Project Evaluation Stage deleted successfully."}, status=status.HTTP_204_NO_CONTENT)
#         except StudentProjectEvaluationStage.DoesNotExist:
            # return Response({"error": "Student Project Evaluation Stage not found."}, status=status.HTTP_404_NOT_FOUND)


class BatchStudentEvaluation(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, id):
        try:
            # Get the batch based on the provided ID
            batch = Batch.objects.get(id=id)
            
            # Get all students in the batch
            students = StudentProfile.objects.filter(batch=batch)
            
            # Get all project assignments for the students in the batch
            student_project_assignments = StudentProjectAssignment.objects.filter(student__in=students)

            # Get all evaluation stages for the students' project assignments
            student_evaluations = StudentProjectEvaluationStage.objects.filter(student_project_assignment__in=student_project_assignments)
            
            # Serialize the evaluation data
            serializer = StudentProjectEvaluationStageSerializer(student_evaluations, many=True)
            return Response(serializer.data, status=200)
        except Batch.DoesNotExist:
            return Response({"error": "Batch not found."}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=500)


class BatchStudentsWithProjects(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, batch_id):
        try:
            batch = Batch.objects.get(id=batch_id)
            students = StudentProfile.objects.filter(batch=batch)
            student_project_assignments = StudentProjectAssignment.objects.filter(student__in=students)

            serializer = StudentProjectAssignmentSerializer(student_project_assignments, many=True)
            return Response(serializer.data, status=200)
        except Batch.DoesNotExist:
            return Response({"error": "Batch not found."}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
        
# class StudentProjectEvaluationCreate(APIView):
#     permission_classes = [IsAuthenticated]
#     authentication_classes = [TokenAuthentication]

#     def post(self, request,id):
#         assign = StudentProjectAssignment.objects.get(id=id)
#         serializer = StudentProjectEvaluationStageSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(student_project_assignment=assign)
#             return Response(serializer.data, status=201)
#         return Response(serializer.errors, status=400)
    
class StudentProjectEvaluationDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request, student_id, project_id):
        # Fetch the evaluations for a specific student and project
        evaluations = StudentProjectEvaluationStage.objects.filter(
            student_project_assignment__student_id=student_id,
            student_project_assignment__project_id=project_id
        )
        serializer = StudentProjectEvaluationStageSerializer(evaluations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class BatchStudentProjectAssignments(APIView):
    def get(self, request, batch_id):
        assignments = StudentProjectAssignment.objects.filter(student__batch_id=batch_id)
        serializer = StudentProjectAssignmentSerializer(assignments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



class BatchWiseAttendanceReport(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    def get(self, request):
        
        batches = AttendanceRecord.objects.values('batch').annotate(
            total_attendance=Count('id'),
            present_count=Count('id', filter=Q(status='Present')),
            absent_count=Count('id', filter=Q(status='Absent'))
        )
        
        
        response_data = []
        for batch in batches:
            batch_id = batch['batch']
            attendance_data = {
                'batch_id': batch_id,
                'total_attendance': batch['total_attendance'],
                'present_count': batch['present_count'],
                'absent_count': batch['absent_count']
            }
            response_data.append(attendance_data)
        
        return Response(response_data)
      


class DailyAttendanceReport(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    def get(self,request):
        daily_reports = AttendanceRecord.objects.values("date").annotate(
            total_attendance = Count('id'),
            present_count = Count('id', filter=Q(status='Present')),
            absent_count = Count('id', filter=Q(status='Absent'))
        )

        response_data = []
        for report in daily_reports:
            report_date = report['date']
            attendance_data = {
                'date':report_date,
                'total_attendance': report['total_attendance'],
                'present_count': report['present_count'],
                'absent_count': report['absent_count']
            }
            response_data.append(attendance_data)
        return Response(response_data)
    

class BatchWiseTaskAssignment(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get(self, request):
        
        batches = Task.objects.values('batch').annotate(
            total_tasks=Count('id'),
            completed_tasks=Count('id', filter=Q(status='completed')),  
            pending_tasks=Count('id', filter=Q(status='pending')),
            in_progress_tasks=Count('id', filter=Q(status='in_progress')),
            overdue_tasks=Count('id', filter=Q(status='overdue')),
            average_mark=Avg('mark'),
            avg_progression=Avg('progression')

        )
        
        
        response_data = []
        for batch in batches:
            batch_id = batch['batch']
            batch_data = {
                'batch_id': batch_id,
                'total_tasks': batch['total_tasks'],
                'completed_tasks': batch['completed_tasks'],
                'pending_tasks': batch['pending_tasks'],
                'in_progress_tasks':batch['in_progress_tasks'],
                'overdue_tasks': batch['overdue_tasks'],
                'average_mark': batch.get('average_mark', 0),
                'avg_progression': batch.get('avg_progression', 0)
            }
            response_data.append(batch_data)
        
        return Response(response_data)
    


class StudentProjectEvaluationView(APIView):
    
    def get(self, request, student_id, project_id):
        # Retrieve the specific project assignments
        assignments = StudentProjectAssignment.objects.filter(student_id=student_id, project_id=project_id)
        
        if assignments.count() == 0:
            return Response({"error": "Project assignment not found."}, status=status.HTTP_404_NOT_FOUND)
        
        # If there are multiple assignments, you can decide how to handle it
        # For now, let's just get the first one
        assignment = assignments.first()
        
        # Fetch evaluations related to that assignment
        evaluations = StudentProjectEvaluationStage.objects.filter(student_project_assignment=assignment)
        serializer = StudentProjectEvaluationStageSerializer(evaluations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request, student_id, project_id):
        try:
            # Check if the StudentProjectAssignment exists
            assignment = StudentProjectAssignment.objects.filter(student_id=student_id, project_id=project_id).first()
            if not assignment:
                return Response({"error": "Project assignment not found."}, status=status.HTTP_404_NOT_FOUND)
            
            data = request.data.copy()
            data['student_project_assignment'] = assignment.id  # Link the assignment to the evaluation
            
            serializer = StudentProjectEvaluationStageSerializer(data=data)
            if serializer.is_valid():
                serializer.save(student_project_assignment=assignment)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class StudentProjectEvaluationCreate(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def post(self, request, student_id, project_id):
        # Use filter and select the first assignment
        assign = StudentProjectAssignment.objects.filter(student__id=student_id, project__id=project_id).first()

        if assign is None:
            return Response({'error': 'Assignment not found'}, status=404)

        # Create the evaluation using the assignment
        serializer = StudentProjectEvaluationStageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(student_project_assignment=assign)
            return Response(serializer.data, status=201)
        
        return Response(serializer.errors, status=400)