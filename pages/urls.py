from django.urls import path
from django.views.generic import TemplateView  # 👈 IMPORT OBRIGATÓRIO

urlpatterns = [
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
]
