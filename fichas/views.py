from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import FichaDNDForm
from .models import FichaDND


@login_required
def minha_ficha(request):
    ficha, criada = FichaDND.objects.get_or_create(jogador=request.user)

    if request.method == "POST":
        form = FichaDNDForm(request.POST, instance=ficha)

        if form.is_valid():
            form.save()
            messages.success(request, "Ficha salva com sucesso!")
            return redirect("fichas:minha_ficha")
    else:
        form = FichaDNDForm(instance=ficha)

    return render(
        request,
        "fichas/ficha.html",
        {"form": form},
    )


@login_required
@permission_required(
    "fichas.view_fichadnd",
    raise_exception=True,
)
def area_mestre(request):
    fichas = FichaDND.objects.select_related("jogador").order_by(
        "nome_personagem", "jogador__email"
    )

    return render(
        request,
        "fichas/area_mestre.html",
        {"fichas": fichas},
    )


@login_required
@permission_required(
    "fichas.change_fichadnd",
    raise_exception=True,
)
def editar_ficha_mestre(request, ficha_id):
    ficha = get_object_or_404(FichaDND, id=ficha_id)

    if request.method == "POST":
        form = FichaDNDForm(request.POST, instance=ficha)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                f"Ficha de {ficha.nome_personagem} atualizada!",
            )

            return redirect("fichas:area_mestre")
    else:
        form = FichaDNDForm(instance=ficha)

    return render(
        request,
        "fichas/editar_ficha_mestre.html",
        {
            "form": form,
            "ficha": ficha,
        },
    )
