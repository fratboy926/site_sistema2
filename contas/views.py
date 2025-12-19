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
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth import get_user_model

from django.contrib.auth import logout, authenticate, login




#def register(request):
 #   if request.method == "POST":
  #      form = UserRegisterForm(request.POST)
   #     if form.is_valid():
    #        user = form.save()
     #       login(request, user)
      #      return redirect("/")
    #else:
     #   form = UserRegisterForm()

    #return render(request, "register.html", {"form": form})



"""def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})"""

"""def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            print(form.errors)  # DEBUG
    else:
        form = CustomUserCreationForm()

    return render(request, 'register.html', {'form': form})"""


"""def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            print("USUÁRIO CRIADO:", user.email)
            return redirect('login')
        else:
            print("ERROS DO FORM:", form.errors)
    else:
        form = CustomUserCreationForm()

    return render(request, 'register.html', {'form': form})"""



# Registrar um usuário

"""def login_view(request):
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
    return render(request, 'login.html')"""


"""def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)

        if user:
            login(request, user)
            return redirect('home')

        return render(request, 'login.html', {
            'error': 'Email ou senha inválidos'
        })

    return render(request, 'login.html')"""




def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

        return render(request, 'login.html', {
            'error': 'Email ou senha inválidos'
        })

    return render(request, 'login.html')





def logout_view(request):
    logout(request)
    return redirect('home')        




# Registrar um usuário

User = get_user_model()
"""def register_view(request):
    if request.user.is_authenticated:   
        return redirect('home')  # Redireciona para home se já estiver logado
    

    if request.method == "POST": # metodo POST
        form = CustomUserCreationForm(request.POST) # Formulário que criamos no forms.py
        if form.is_valid(): # se formulário for valido registra usuário
            usuario = form.save(commit=True)
            usuario.is_valid = True
            usuario.save()

            User.objects.create_user(
            email=email,
            password=password
        )

            group = Group.objects.get(name='usuario')
            usuario.groups.add(group)
            messages.success(request, 'Registrado. Agora faça o login para começar!')
            
            return redirect('login') # Redireciona para login
        else:
            # Tratar quando usuario já existe, senhas... etc...
            messages.error(request, 'A senha deve ter pelo menos 1 caractere maiúsculo, \
                1 caractere especial e no minimo 8 caracteres.')
    form = CustomUserCreationForm() # Inicialmente carrega o formulário no template, os campos etc..
    return render(request, "register.html",{"form": form})"""


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            usuario = form.save()  # JÁ cria com senha criptografada

            group = Group.objects.get(name='usuario')
            usuario.groups.add(group)

            messages.success(
                request,
                'Registrado com sucesso. Faça login para continuar.'
            )

            return redirect('login')
        else:
            messages.error(request, 'Erro ao registrar usuário.')

    else:
        form = CustomUserCreationForm()

    return render(request, "register.html", {"form": form})


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .forms import LoginForm


"""def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            # ⚠️ Django AINDA espera 'username'
            user = authenticate(
                request,
                username=email,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect("/")
            else:
                messages.error(request, "Usuário ou senha inválidos")
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})


def register(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()  # 🔑 senha correta aqui
            messages.success(request, 'Conta criada com sucesso!')
            return redirect('login')
        else:
            print(form.errors)
    else:
        form = CustomUserCreationForm()

    return render(request, 'register.html', {'form': form})"""


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .forms import LoginForm
from .forms import CustomUserCreationForm

from django.contrib.auth import logout
from django.shortcuts import redirect

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect("/")
            else:
                messages.error(request, "Usuário ou senha inválidos")
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Conta criada com sucesso!')
            return redirect('login')
        else:
            print(form.errors)
    else:
        form = CustomUserCreationForm()

    return render(request, 'register.html', {'form': form}) 



def logout_view(request):
    # Adiciona a mensagem antes de sair
    messages.info(request, "Você saiu do sistema com sucesso.")
    logout(request)
    return redirect('login')  # ou onde quiser redirecionar



        

