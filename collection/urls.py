from django.urls import path
from home import views

urlpatterns = [
    path('', views.collection, name='Shop By Collections'),
]