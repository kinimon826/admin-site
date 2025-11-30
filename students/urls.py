from django.urls import path
from .views import (studentsList, worksList, CompanymysList, zaiavkasList, rabotasList
)

urlpatterns = [
    path("students/", studentsList.as_view()),
    path("works/", worksList.as_view()),
    path("Companymys/", CompanymysList.as_view()),
    path("zaiavkas/", zaiavkasList.as_view()),
    path("rabotas/", rabotasList.as_view()),
]
