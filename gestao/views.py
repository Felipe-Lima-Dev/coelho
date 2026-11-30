from django.shortcuts import render, redirect, get_object_or_404
from .models import Viagem, PassageiroViagem
from login.models import Passageiro
from django.contrib.auth.decorators import login_required


# Listagem das viagens
@login_required(login_url='entrar')
def listar_viagens(request):
    viagens = Viagem.objects.all()
    context = {'viagens': viagens}
    return render(request, 'gestao/relacaoviagens.html', context)


# Cadastro de viagem
@login_required(login_url='entrar')
def nova_viagem(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        cidade_inicio = request.POST.get('cidade_inicio')
        cidade_termino = request.POST.get('cidade_termino')
        data_inicio = request.POST.get('data_inicio')
        horario_saida = request.POST.get('horario_saida')
        
        Viagem.objects.create(
            nome = nome,
            descricao = descricao,
            cidade_inicio = cidade_inicio,
            cidade_termino = cidade_termino,
            data_inicio = data_inicio,
            horario_saida = horario_saida,
        )
        return redirect('listar_viagens')
        
    return render(request, 'gestao/novaviagem.html')


# Tabela de passageiros
@login_required(login_url='entrar')
def detalhes_viagem(request, viagem_id):
    viagem = get_object_or_404(Viagem, id=viagem_id)
    passageiros = PassageiroViagem.objects.filter(viagem=viagem)
    
    context = {
        'viagem': viagem,
        'passageiros': passageiros
    }
    return render(request, 'gestao/viagem.html', context)

# Detalhes da viagem
@login_required(login_url='entrar')
def infos_viagem(request, viagem_id):
    viagem = get_object_or_404(Viagem, id=viagem_id)
    context = {'viagem': viagem}
    return render(request, 'gestao/detalhesviagem.html', context)

# Editar viagem
@login_required(login_url='entrar')
def editar_viagem(request, viagem_id):
    viagem = get_object_or_404(Viagem, id=viagem_id)
    context = {'viagem': viagem}
    if request.method == 'POST':
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        cidade_inicio = request.POST.get('cidade_inicio')
        cidade_termino = request.POST.get('cidade_termino')
        data_inicio = request.POST.get('data_inicio')
        horario_saida = request.POST.get('horario_saida')
        
        Viagem.objects.update(
            nome = nome,
            descricao = descricao,
            cidade_inicio = cidade_inicio,
            cidade_termino = cidade_termino,
            data_inicio = data_inicio,
            horario_saida = horario_saida,
        )
        return redirect('listar_viagens')
        
    return render(request, 'gestao/novaviagem.html', context)

# Deletar viagem
@login_required(login_url='entrar')
def delete_viagem(request, viagem_id):
    viagem = get_object_or_404(Viagem, id=viagem_id)
    if request.method == 'POST':
        viagem.delete()
        return redirect('listar_viagens')
    context = {'viagem': viagem}
    return render(request, 'gestao/deletarviagem.html', context)

# Cadastro de passageiro
@login_required(login_url='entrar')
def novo_passageiro(request, viagem_id):
    viagem = get_object_or_404(Viagem, id=viagem_id)
    passageiros = Passageiro.objects.all()
    context = {
        'viagem': viagem,
        'passageiros': passageiros
    }
    return render(request, 'gestao/novopassageiro.html', context)

# Vinculo de passageiro
@login_required(login_url='entrar')
def vinculo_passageiro(viagem_id, passageiro_id):
    viagem = get_object_or_404(Viagem, id=viagem_id)
    passageiro = get_object_or_404(Passageiro, id=passageiro_id)
    
    PassageiroViagem.objects.create(
        viagem = viagem,
        passageiro = passageiro
    )
    return redirect('detalhes_viagem', viagem_id=viagem.id)

# Detalhes do passageiro
@login_required(login_url='entrar')
def detalhes_passageiro(request, passageiro_id):
    passageiro = get_object_or_404(PassageiroViagem, id=passageiro_id)
    context = {'passageiro': passageiro}
    return render(request, 'gestao/detalhespassageiro.html', context)

# Editar passageiro
@login_required(login_url='entrar')
def editar_passageiro(request, passageiro_id):
    passageiro = get_object_or_404(PassageiroViagem, id=passageiro_id)
    context = {'passageiro': passageiro}
    
    if request.method == 'POST':
        nome = request.POST.get('nome')
        documento = request.POST.get('documento')
        nacionalidade = request.POST.get('nacionalidade')
        telefone = request.POST.get('telefone')
        data_nascimento = request.POST.get('data_nascimento')
        nome_emergencia = request.POST.get('nome_emergencia')
        telefone_emergencia = request.POST.get('telefone_emergencia')
        presente = request.POST.get('presente')
        if presente == None:
            presente = 'off'
        
        PassageiroViagem.objects.update(
            nome = nome,
            documento = documento,
            nacionalidade = nacionalidade,
            telefone = telefone,
            data_nascimento = data_nascimento,
            nome_emergencia = nome_emergencia,
            telefone_emergencia = telefone_emergencia,
            presente = presente
        )
        return redirect('listar_viagens')
        
    return render(request, 'gestao/editarpassageiro.html', context)

# Deletar passageiro
@login_required(login_url='entrar')
def delete_passageiro(request, passageiro_id):
    passageiro = get_object_or_404(PassageiroViagem, id=passageiro_id)
    if request.method == 'POST':
        passageiro.delete()
        return redirect('listar_viagens')
    context = {'passageiro': passageiro}
    return render(request, 'gestao/deletarpassageiro.html', context)