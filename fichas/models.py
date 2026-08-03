from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class FichaDND(models.Model):
    jogador = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ficha_dnd",
    )

    nome_personagem = models.CharField(max_length=100, blank=True)
    raca = models.CharField("Raça", max_length=50, blank=True)
    classe = models.CharField(max_length=50, blank=True)
    nivel = models.PositiveSmallIntegerField(
        "Nível",
        default=1,
        validators=[MinValueValidator(1)],
    )

    forca = models.PositiveSmallIntegerField("Força", default=10)
    destreza = models.PositiveSmallIntegerField(default=10)
    constituicao = models.PositiveSmallIntegerField("Constituição", default=10)
    inteligencia = models.PositiveSmallIntegerField("Inteligência", default=10)
    sabedoria = models.PositiveSmallIntegerField(default=10)
    carisma = models.PositiveSmallIntegerField(default=10)

    pontos_vida_atual = models.PositiveIntegerField(default=10)
    pontos_vida_maximo = models.PositiveIntegerField(default=10)
    classe_armadura = models.PositiveSmallIntegerField(default=10)

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        nome = self.nome_personagem or "Personagem sem nome"
        return f"{nome} — {self.jogador.email}"
