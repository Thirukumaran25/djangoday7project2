from django.urls import path
from . import views




urlpatterns = [
    path('', views.uploadresume, name='uploadresume'),
    path('resume/', views.resume_list, name='resume_list')
]

