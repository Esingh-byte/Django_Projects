from django.urls import path
from home import views

urlpatterns = [
    path('', views.occasions, name='Shop By Occasions'),
]