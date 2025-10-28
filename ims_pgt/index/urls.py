from django.urls import path
from . views import *

urlpatterns = [

    path('register/',RegisterView.as_view(),name='register'),
    path('users/<int:role>/', UserListView.as_view(), name='user-list-by-role'),
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('login/',LoginAPI.as_view(),name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('courses_all/', CourseListCreateAPIView.as_view(), name='course-list-create'),
    path('course/<int:pk>/', CourseDetailAPIView.as_view(), name='course-detail'),
    path('subjects/<int:id>/', SubjectListCreateAPIView.as_view(), name='subject-list-create'),
    path('subjects_det/<int:pk>/', SubjectDetailAPIView.as_view(), name='subject-detail'),
    path('batches/',BatchCreateView.as_view(),name='batch-create'),
    path('batches/<int:id>/',BatchDetailView.as_view(),name='batch-detail'),

    path('courses/', CourseListAPIView.as_view(), name='course-list'),
    path('batches/', BatchListAPIView.as_view(), name='batch-list'),
    
    path('courses/<int:course_id>/batches/', CourseBatchesView.as_view(), name='course-batches'),
    

]

