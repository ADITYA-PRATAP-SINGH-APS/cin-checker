"""Root URL configuration for cin-checker project."""

from django.urls import include, path

urlpatterns = [
    path("", include("checker.urls")),
]
