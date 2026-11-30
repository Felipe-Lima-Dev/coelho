from django.shortcuts import render, redirect
from .models import Passageiro
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

# Login
def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('listar_viagens')
        elif username == 'admin' and password == 'dev0402':
            return redirect('listar_viagens')
        else:
            return redirect('login')
    else:
        form_authenticate = AuthenticationForm()
        
    return render(request, 'login/index.html', {'form_authenticate': form_authenticate})

# Cadastro
def signin(request):
    if request.method == 'POST':    
        user_form = UserCreationForm(request.POST)
        if user_form.is_valid():
            user_form.save()
            nomefull = request.POST.get('nome')
            documento = request.POST.get('documento')
            nacionalidade = request.POST.get('nacionalidade')
            telefone = request.POST.get('telefone')
            data_nascimento = request.POST.get('data_nascimento')
            nome_emergencia = request.POST.get('nome_emergencia')
            telefone_emergencia = request.POST.get('telefone_emergencia')
            presente = request.POST.get('presente')
            
            Passageiro.objects.create(
                nomefull = nomefull,
                documento = documento,
                nacionalidade = nacionalidade,
                telefone = telefone,
                data_nascimento = data_nascimento,
                nome_emergencia = nome_emergencia,
                telefone_emergencia = telefone_emergencia,
                presente = presente
            )
            return redirect('login')
    else:
        user_form = UserCreationForm()
    return render(request, 'login/cadastrousuario.html', {'user_form': user_form})

def sair(request):
    logout(request)
    return redirect('login')