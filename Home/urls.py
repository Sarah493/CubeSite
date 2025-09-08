# Home/urls.py

from django.urls import path
from . import views

app_name = 'Home'

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('algorithms', views.algorithms, name='algorithms'),
]