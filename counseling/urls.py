from django.urls import path
from . import views

urlpatterns = [
    path('', views.expert_list, name='expert_list'),
    path('apply/', views.reservation_create, name='reservation_create'),
    path('done/', views.reservation_done, name='reservation_done'),
]