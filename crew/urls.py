from django.urls import path
from . import views

urlpatterns = [
    path('apply/', views.crew_apply, name='crew_apply'),
    path('done', views.crew_done, name='crew_done')
]