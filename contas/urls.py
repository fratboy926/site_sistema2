"""from django.urls import path
from contas import views
from . views import login_view, timeout_view
from django.contrib.auth.views import LoginView
from . import views
from .views import register
from .views import login_view, timeout_view, register


urlpatterns = [
    #path('timeout/', views.timeout_view, name='timeout'),  
    #path('login/', login_view, name='login'),

    #path("register/", register, name="register"),

    path("login/", login_view, name="login"),
    #path("register/", register, name="register"),
    path("timeout/", timeout_view, name="timeout"), 
    path("register/", register, name="register"),

    
]  """

from django.urls import path
from .views import register
from contas import views

urlpatterns = [
    path("register/", register, name="register"),

    path("criar-conta/", views.register_view, name="register"),

]









