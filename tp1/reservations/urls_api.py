"""Routes de l'API JSON."""

from django.urls import path

from . import views_api

app_name = "api"

urlpatterns = [
    path("materiels/", views_api.liste, name="liste"),
    path("materiels/<reference:reference>/", views_api.detail, name="detail"),
]
