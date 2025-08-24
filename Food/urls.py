from django.urls import path
from . import views

urlpatterns = [
    path("post_selection/", views.post_selection, name="post_selection"),
]


