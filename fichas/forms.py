from django import forms
from .models import FichaDND


class FichaDNDForm(forms.ModelForm):
    class Meta:
        model = FichaDND

        fields = [
            "nome_personagem",
            "nivel",
            "raca",
            "classe",
            "forca",
            "destreza",
            "constituicao",
            "inteligencia",
            "sabedoria",
            "carisma",
            "pontos_vida_atual",
            "pontos_vida_maximo",
            "classe_armadura",
        ]

        labels = {
            "nome_personagem": "Nome do personagem",
            "pontos_vida_atual": "Pontos de vida atuais",
            "pontos_vida_maximo": "Pontos de vida máximos",
            "classe_armadura": "Classe de armadura",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for campo in self.fields.values():
            campo.widget.attrs["class"] = "form-control"

            if isinstance(campo.widget, forms.NumberInput):
                campo.widget.attrs["class"] += " text-center"
