
from django.urls import path
from . views import *


urlpatterns = [
    path('students/', StudentPrfleCreate.as_view(),name='students'),
    path('student_profile/', StudentProfileView.as_view(), name='student_profile'),
    path('students/<int:id>/',StudentPrfleDetail.as_view(),name='students-detail'),
    path('edit-profile/<int:id>/', StudentEdit.as_view(), name='student-edit-profile'),
    path('enrollment/', EnrollmentCreate.as_view(), name='enrollment'),
    path('enrollment/<int:id>/', EnrollmentDetailView.as_view(), name='enrollment-detail'),
    path('exam_attendance/', ExamAttendanceListAPIView.as_view(), name='exam-attendance-list'),
    path('exam_attendance_create/<int:exam_id>/<int:student_id>/', ExamAttendanceCreateAPIView.as_view(), name='exam-attendance-create'),
    path('exam_attendance/<int:exam_id>/<int:student_id>/', ExamAttendanceDetailAPIView.as_view(), name='exam-attendance-detail'),


    path('exam_results/', ExamResultListAPIView.as_view(), name='exam-result-list'),
    path('exam_results_create/<int:exam_id>/<int:student_id>/', ExamResultCreateAPIView.as_view(), name='exam-result-create'),
    path('exam_results/<int:exam_id>/<int:student_id>/', ExamResultDetailAPIView.as_view(), name='exam-result-detail'),
    path('exams/<int:exam_id>/students/<int:student_id>/result/', ExamResultDetailAPIView2.as_view(), name='exam-result-detail2'),
    path('batch-attendance-report/', BatchWiseAttendanceReport.as_view(), name='batch-wise-attendance-report'),
    path('daily-attendance-report/', DailyAttendanceReport.as_view(), name='daily-attendance-report'),
    path('batch-wise-tasks/', BatchWiseTaskAssignment.as_view(), name='batch-wise-task-assignment'),

   
    path('batch_project/<int:batch_id>/<int:project_id>/', BatchProjectAssignmentCreateAPIView.as_view(), name='batch-project-assign'),
    path('batch_project_list/', BatchProjectAssignmentListAPIView.as_view(), name='batch-project-assignment-list'),

 
    path('student/<int:student_id>/<int:project_id>/', StudentProjectAssignmentCreateAPIView.as_view(), name='student-project-assign'),
    path('student/<int:student_id>/assignments/', StudentProjectAssignmentCreateAPIView.as_view(), name='student-project-assignment-detail'),
    path('student/assignments/', StudentProjectAssignmentListAPIView.as_view(), name='student-project-assignment-list'),
    path('student_projects/<int:student_id>/', StudentProjectsView.as_view(), name='student-projects'),



  
    # path('batch-project-evaluation/create/<int:batch_project_assignment_id>/', BatchProjectEvaluationStageCreateAPIView.as_view(), name='create-batch-evaluation-stage'),
    # path('batch-project-evaluation/', BatchProjectEvaluationStageListAPIView.as_view(), name='list-batch-evaluation-stages'),
    # path('batch-project-evaluation/<int:batch_project_evaluation_stage_id>/', BatchProjectEvaluationStageDetailAPIView.as_view(), name='detail-batch-evaluation-stage'),
    # path('batch-project-evaluation/delete/<int:batch_project_evaluation_stage_id>/', BatchProjectEvaluationStageDeleteAPIView.as_view(), name='delete-batch-evaluation-stage'),

   
    # path('student-project-evaluation/create/<int:student_project_assignment_id>/', StudentProjectEvaluationStageCreateAPIView.as_view(), name='create-student-evaluation-stage'),
    # path('student-project-evaluation/', StudentProjectEvaluationStageListAPIView.as_view(), name='list-student-evaluation-stages'),
    # path('student-project-evaluation/<int:student_project_evaluation_stage_id>/', StudentProjectEvaluationStageDetailAPIView.as_view(), name='detail-student-evaluation-stage'),
    # path('student-project-evaluation/delete/<int:student_project_evaluation_stage_id>/', StudentProjectEvaluationStageDeleteAPIView.as_view(), name='delete-student-evaluation-stage'),   
    path('batch_project_eva/<int:id>/', BatchStudentEvaluation.as_view(), name='batch_project_evaluation'),
    path('batch_students_projects/<int:batch_id>/', BatchStudentsWithProjects.as_view(), name='batch_students_projects'),
    # path('student_project_evaluation/create/<int:id>/', StudentProjectEvaluationCreate.as_view(), name='create_student_project_evaluation'),
    path('student/<int:student_id>/project/<int:project_id>/evaluations/', StudentProjectEvaluationDetailAPIView.as_view(), name='student-project-evaluations'),
    path('batch/<int:batch_id>/student-project-assignments/', BatchStudentProjectAssignments.as_view(), name='batch_student_project_assignments'),
    path('st_batch/<int:id>/', StudentBatch.as_view(), name='batch-students'),
    path('students/', StudentGetAll.as_view(),name='students'),
    path('students-detail/<int:id>/', StudentGet.as_view(),name='students-detail'),
    path('students-create/<int:user_id>/', StudentCreateView.as_view(), name='students-create'),
    path('students-edit/<int:id>/', StudentEdit.as_view(), name= 'students-edit'),
    path('students-delete/<int:id>/', StudentDelete.as_view(), name='student-delete'),

    # path('student_project_evaluation/create/<int:project_id>/', StudentProjectEvaluationCreate.as_view(), name='create_student_project_evaluation'),
    path('student_project_evaluation/create/<int:student_id>/<int:project_id>/', 
     StudentProjectEvaluationCreate.as_view(), name='create_student_project_evaluation'),

    path('student_project_evaluation/<int:student_id>/<int:project_id>/', StudentProjectEvaluationView.as_view(), name='student_project_evaluation'),


]

