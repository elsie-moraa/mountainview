from django.urls import path
from . import views

urlpatterns = [
    # Members
    path('members/', views.MemberList.as_view(), name='member_list'),
    path('members/add/', views.MemberCreate.as_view(), name='member_create'),
    path('members/<int:pk>/', views.MemberDetail.as_view(), name='member_detail'),
    path('members/<int:pk>/edit/', views.MemberUpdate.as_view(), name='member_update'),
    path('members/<int:pk>/delete/', views.MemberDelete.as_view(), name='member_delete'),

    # Departments
    path('departments/', views.DepartmentList.as_view(), name='department_list'),
    path('departments/add/', views.DepartmentCreate.as_view(), name='department_create'),
    path('departments/<int:pk>/', views.DepartmentDetail.as_view(), name='department_detail'),
    path('departments/<int:pk>/edit/', views.DepartmentUpdate.as_view(), name='department_update'),
    path('departments/<int:pk>/delete/', views.DepartmentDelete.as_view(), name='department_delete'),

    # Councils
    path('councils/', views.CouncilList.as_view(), name='council_list'),
    path('councils/add/', views.CouncilCreate.as_view(), name='council_create'),
    path('councils/<int:pk>/', views.CouncilDetail.as_view(), name='council_detail'),
    path('councils/<int:pk>/edit/', views.CouncilUpdate.as_view(), name='council_update'),
    path('councils/<int:pk>/delete/', views.CouncilDelete.as_view(), name='council_delete'),

    # Projects
    path('projects/', views.ProjectList.as_view(), name='project_list'),
    path('projects/add/', views.ProjectCreate.as_view(), name='project_create'),
    path('projects/<int:pk>/', views.ProjectDetail.as_view(), name='project_detail'),
    path('projects/<int:pk>/edit/', views.ProjectUpdate.as_view(), name='project_update'),
    path('projects/<int:pk>/delete/', views.ProjectDelete.as_view(), name='project_delete'),

    # Donations
    path('donations/', views.DonationList.as_view(), name='donation_list'),
    path('donations/add/', views.DonationCreate.as_view(), name='donation_create'),
    path('donations/<int:pk>/', views.DonationDetail.as_view(), name='donation_detail'),
    path('donations/<int:pk>/edit/', views.DonationUpdate.as_view(), name='donation_update'),
    path('donations/<int:pk>/delete/', views.DonationDelete.as_view(), name='donation_delete'),

    # Gallery
    path('gallery/', views.PhotoList.as_view(), name='photo_list'),
    path('gallery/add/', views.PhotoCreate.as_view(), name='photo_create'),
    path('gallery/<int:pk>/', views.PhotoDetail.as_view(), name='photo_detail'),
    path('gallery/<int:pk>/edit/', views.PhotoUpdate.as_view(), name='photo_update'),
    path('gallery/<int:pk>/delete/', views.PhotoDelete.as_view(), name='photo_delete'),
]
