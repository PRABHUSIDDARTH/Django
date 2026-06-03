from django.urls import path
from . import views
urlpatterns=[
    path("hello", views.hello_world_view, name="Hello_world" ),
    path("python", views.hello_python,name="Hello Python"),
    path("welcome_render", views.welcome, name="welcome")
]