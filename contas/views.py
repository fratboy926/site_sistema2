"""from django.shortcuts import render

from django.contrib import messages

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
# Crefrom accounts.models import MyUserate your views here.

from contas.models import MyUser
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import MyUser

@login_required
def minha_view(request):
    user = request.user  # 👈 correto
    return render(request, "index.html", {"user": user})




#users = MyUser.objects.values("email", "is_active", "is_staff")


def timeout_view(request):
    return render(request, 'timeout.html')   

def login_view(request):

    if request.method == 'POST': # metodo POST



        email = request.POST.get('email') # Valor do campo email


        password = request.POST.get('password') # Valor do campo password 


        user = authenticate(request, email=email, password=password) # Retorna a autenticação


        if user is not None: # se user não for none ou underfine 


            login(request, user) # faz login no sistema


            return redirect('home') # Volta para rota home 


        else:


            messages.error(request, 'Email ou senha inválidos') # senão, retorna mensagem de erro


    if request.user.is_authenticated: # se usuario acessar a rota /login, já estiver autenticado retorna para home


        return redirect('home')

    #return render(request, 'login.html')
    return render(request, 'contas/login.html')"""

"""from django.shortcuts import render, redirect

from django.contrib.auth import login
from .forms import UserRegisterForm



def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # já loga
            return redirect("/")
    else:
        form = UserRegisterForm()

    return render(request, "register.html", {"form": form})"""
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserRegisterForm

from django.contrib import messages
from contas.forms import CustomUserCreationForm
from django.contrib.auth.models import Group


def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("/")
    else:
        form = UserRegisterForm()

    return render(request, "register.html", {"form": form})


# Registrar um usuário

def login_view(request):
    if request.method == 'POST': # metodo POST
        email = request.POST.get('email') # Valor do campo email
        password = request.POST.get('password') # Valor do campo password 
        user = authenticate(request, email=email, password=password) # Retorna a autenticação
        if user is not None: # se user não for none ou underfine 
            login(request, user) # faz login no sistema
            return redirect('home') # Volta para rota home 
        else:
            messages.error(request, 'Email ou senha inválidos') # senão, retorna mensagem de erro
    if request.user.is_authenticated: # se usuario acessar a rota /login, já estiver autenticado retorna para home
        return redirect('home')
    return render(request, 'login.html')





# Registrar um usuário
def register_view(request):
    if request.user.is_authenticated:   
        return redirect('home')  # Redireciona para home se já estiver logado
    

    if request.method == "POST": # metodo POST
        form = CustomUserCreationForm(request.POST) # Formulário que criamos no forms.py
        if form.is_valid(): # se formulário for valido registra usuário
            usuario = form.save(commit=False)
            usuario.is_valid = False
            usuario.save()

            group = Group.objects.get(name='usuario')
            usuario.groups.add(group)
            messages.success(request, 'Registrado. Agora faça o login para começar!')
            
            return redirect('login') # Redireciona para login
        else:
            # Tratar quando usuario já existe, senhas... etc...
            messages.error(request, 'A senha deve ter pelo menos 1 caractere maiúsculo, \
                1 caractere especial e no minimo 8 caracteres.')
    form = CustomUserCreationForm() # Inicialmente carrega o formulário no template, os campos etc..
    return render(request, "register.html",{"form": form})

