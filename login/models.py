from django.db import models

class Passageiro(models.Model):
    # Campos do 'novopassageiro.html'
    nomefull = models.CharField(max_length=150)
    documento = models.CharField(max_length=20)
    nacionalidade = models.CharField(max_length=50)
    telefone = models.CharField(max_length=20)
    data_nascimento = models.DateField()
    nome_emergencia = models.CharField(max_length=150)
    telefone_emergencia = models.CharField(max_length=20)
    
    # Campo para o Status/Presença
    presente = models.CharField(default='off')

    # Relação Pai-Filho com PROTECT
    # viagem = models.ForeignKey(Viagem, on_delete=models.PROTECT, related_name='passageiros')

    def __str__(self):
        return self.nome