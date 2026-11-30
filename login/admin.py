from django.contrib import admin
from .models import Passageiro

# Registramos os modelos para que apareçam no painel de administração
admin.site.register(Passageiro)