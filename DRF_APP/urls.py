
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from DRF_APP import views
from DRF_APP.views import studentViewSet

router = DefaultRouter()
router.register(r'users', studentViewSet, basename='user')
urlpatterns =[
     path("student_list",views.student_list,name="student_list"),
     path("student_detail/<int:id>/", views.student_detail, name="student_detail"),
     path("teacher_list",views.teacher_list.as_view(),name="teacher_list"),
     path("teacher_detail/<int:id>/",views.teacher_detail.as_view(), name="teacher_detail"),
     path("std_List",views.std_List.as_view(),name='std_List'),
     path("Std_Detail/<int:pk>/", views.Std_Detail.as_view(),name='Std_Detail'),
     path("",include(router.urls)),
]
