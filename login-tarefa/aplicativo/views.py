from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login as login_django
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.
def cadastro(request):
    if request.method == 'GET':
        return render(request, 'cadastro.html')
    else:
        username = request.POST.get('username')
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        user= User.objects.filter(username=username).first()

        if user:
            return HttpResponse('ja existe um usuário com esse nome')
        user = User.objects.create_user(username=username, email=email, password=senha)
        user.save()

        return HttpResponse('usuário cadastrado com sucesso')

def login(request):
    if request.method =='GET':
        return render(request, 'login.html')
    else:
        username= request.POST.get('username')
        senha= request.POST.get('senha')

        user = authenticate(username=username, password=senha)
        if user:
            login_django(request, user)
            return render(request, 'plataforma.html')
        else:
            return HttpResponse('usuário ou senha inválidos')

@login_required(login_url='login/')
def plataforma(request):
    return render(request, 'plataforma.html')

def home(request):
    return render(request, 'home.html')

# View para realizar logout.
def logout(request):
    # Realiza o logout do usuário, encerrando a sessão.
    logout(request)

    # Exibe uma mensagem informativa e redireciona para a página de login.
    messages.info(request, 'Você saiu')
    return redirect('home')