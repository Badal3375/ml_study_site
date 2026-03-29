from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('algorithms/', views.algorithms_page, name='algorithms'),
    path('algorithms/<str:algo_id>/', views.algorithm_detail, name='algorithm_detail'),
    path('metrics/', views.metrics_page, name='metrics'),
    path('metrics/<str:metric_id>/', views.metric_detail, name='metric_detail'),
]
