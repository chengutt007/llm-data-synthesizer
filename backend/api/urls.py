from django.urls import path
from . import views

urlpatterns = [
    path('extract/', views.extract_data, name='extract_data'),
    path('query/', views.query_data, name='query_data'),
]
