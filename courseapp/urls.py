from django.urls import path
from .import views
urlpatterns=[
    path('',views.home,name='home'),
    path('course',views.course,name='course'),
    path('add_course',views.add_course,name='add_course'),
    path('student',views.student,name='student'),
    path('add_student',views.add_student,name='add_student'),
    path('show',views.show,name='show'),
    path('edit/<int:pk>',views.edit,name='edit'),
    path('edit_student/<int:pk>',views.edit_student,name='edit_student'),
    path('delete/<int:pk>',views.delete,name='delete')
]