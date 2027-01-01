from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("activateCell/", views.activateCell, name="activateCell"),
    path("powerLevel/", views.powerLevel, name="powerLevel"),
    path("getProgress/", views.getProgress, name="getProgress")
]
