from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='main'),
    path("members/", views.members, name = "members"),
    path('members/<int:member_id>/', views.member_details, name='member_details'),
]