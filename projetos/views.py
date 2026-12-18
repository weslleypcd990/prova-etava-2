from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView

# Tire o # da linha abaixo depois de criar o ProjetoForm e o IntegranteFormSet:
# from .forms import IntegranteFormSet, ProjetoForm
from .models import Projeto, Integrante


def index(request):
    projetos = Projeto.objects.all()
    return render(request, "projetos/index.html", {"projetos": projetos})


def detalhe(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)
    return render(request, "projetos/projeto_detail.html", {"projeto": projeto})

def login(request):
    projetos = Integrante.objects.all()
    return render(request, 'contas/login.html', {"contas": contas})