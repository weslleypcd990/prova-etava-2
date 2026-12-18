from django.conf import settings
from django.core.validators import FileExtensionValidator, MinLengthValidator, RegexValidator
from django.db import models

# Tire o # da linha abaixo depois de criar as funções no validators.py:
# from .validators import validar_minimo_palavras, validar_tamanho_arquivo


class Projeto(models.Model):
    class Area(models.TextChoices):
        INFORMATICA = "INF", "Informática"
        ALIMENTOS = "ALI", "Alimentos"
        MEIO_AMBIENTE = "AMB", "Meio ambiente"
        EDUCACAO = "EDU", "Educação"
        OUTRAS = "OUT", "Outras"

    titulo = models.CharField("título", max_length=100, unique=True)
    resumo = models.TextField("resumo", max_length=200)
    area = models.CharField("área", max_length=3, choices=Area, default=Area.INFORMATICA)
    orientador = models.CharField("orientador", max_length=100)
    coorientador = models.CharField("coorientador", max_length=100, blank=True)
    criado_em = models.DateTimeField("cadastrado em", auto_now_add=True)
    banners = models.ImageField('banners/')
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="autor",
        on_delete=models.CASCADE,
        related_name="projetos",
        null=True,
        editable=False,
    )

    class Meta:
        ordering = ["titulo"]
        verbose_name = "projeto"
        verbose_name_plural = "projetos"

    def __str__(self):
        return self.titulo


class Integrante(models.Model):
    nome = models.CharField("nome", max_length=100)
    matricula = models.IntegerField("matrícula", max_length=14)
    projeto = models.ForeignKey(
        Projeto,
        verbose_name="projeto",
        on_delete=models.CASCADE,
        related_name="integrantes",
    )

    class Meta:
        ordering = ["nome"]
        verbose_name = "integrante"
        verbose_name_plural = "integrantes"

    def __str__(self):
        return self.nome
