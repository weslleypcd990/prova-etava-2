from django import forms
from django.forms import inlineformset_factory

from .models import Integrante, Projeto

class ProjetoForm (ModelForm):
    titulo = models.Form()
    resumo =
    area = 
    orientador = 
    coorientador = 