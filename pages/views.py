from django.shortcuts import render

from django.contrib import messages 
from django.contrib.auth import authenticate, login 
from django.shortcuts import redirect

# Create your views here.

#def index (request):

   # context = {

    #        'messagem': messages.success(request, 'mensagem de sucesso!')
    #}   



    #return render(request, 'index.html', context)



def login_view(request):
    if request.method == "POST":
        email = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=email, password=password)

        if user:
            login(request, user)
            return redirect("/")
        else:
            return render(request, "login.html", {
                "error": "Email ou senha inválidos"
            })

    return render(request, "login.html")


def timeout_view(request):
    return render(request, "timeout.html")




