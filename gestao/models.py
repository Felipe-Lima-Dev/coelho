from django.db import models
from login.models import Passageiro

class Viagem(models.Model):
    # Campos do 'novaviagem.html'
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    cidade_inicio = models.CharField(max_length=100)
    cidade_termino = models.CharField(max_length=100)
    data_inicio = models.DateField()
    horario_saida = models.TimeField()

    def __str__(self):
        return self.nome


class PassageiroViagem(models.Model):
    # Campos do 'novopassageiro.html'
    passageiro = models.ForeignKey(Passageiro, on_delete=models.PROTECT, related_name='passageiros')

    # Campo para o Status/Presença
    presente = models.CharField(default='off')

    # Relação Pai-Filho com PROTECT
    viagem = models.ForeignKey(Viagem, on_delete=models.PROTECT, related_name='passageiros')

    def __str__(self):
        return self.nome
    