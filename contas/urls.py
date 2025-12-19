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
from django.urls import include
#from .views import register
from contas import views
from .views import register_view, login_view
from django.contrib.auth import views as auth_views




urlpatterns = [

    path('change_password/', auth_views.PasswordChangeView.as_view()),
    path('password_change/done/', auth_views.PasswordChangeDoneView.as_view(template_name='registration/change_password_done.html'), name='password_change_done'),
   # path("login/", login_view, name="login"),
   # path("timeout/", timeout_view, name="timeout"), 
   # path("register/", register, name="register"), 
   ]

urlpatterns = [

   path("", include("django.contrib.auth.urls")),  # Django auth
   # path("register/", register, name="register"),
   # path("sair/", views.timeout_view, name="timeout"),
    path("login/", login_view, name="login"),
    path('sair/', views.logout_view, name='logout'),
    path("criar-conta/", register_view, name="register"),
   

]









