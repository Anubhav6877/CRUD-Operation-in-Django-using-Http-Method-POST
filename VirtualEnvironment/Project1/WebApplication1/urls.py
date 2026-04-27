from django.contrib import admin
from django.urls import path
from . import views

urlpatterns=[
    path('New-Students',views.NewStudents),
    path('Insert-Students',views.InsertStudents),
    path('View-Students',views.ViewStudents),
]