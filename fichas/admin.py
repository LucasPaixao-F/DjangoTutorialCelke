from django.contrib import admin
from .models import FichaDND

@admin.register(FichaDND)
class FichaDNDAdmin(admin.ModelAdmin):
    list_display = (
        "nome_personagem",
        "jogador",
        "classe",
        "nivel",
        "atualizado_em",
    )

    search_fields = (
        "nome_personagem",
        "jogador__email",
        "jogador__first_name",
    )

    list_filter = (
        "classe",
        "nivel",
    )


# Register your models here.
