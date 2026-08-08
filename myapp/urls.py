# myapp/urls.py
from django.urls import path
from .views import CriminalListCreateView, FaceMatchView
from django.views.generic import TemplateView
urlpatterns = [
    path('', TemplateView.as_view(template_name="index.html")),  # Your frontend
    path('api/criminals/', CriminalListCreateView.as_view(), name='criminals'),
    path('api/check-face/', FaceMatchView.as_view(), name='check-face'),
]


