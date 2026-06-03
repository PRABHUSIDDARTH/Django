from django.urls import path
from . import views

urlpatterns=[
    path("airdraw", views.airdraw, name="AirDraw")
]