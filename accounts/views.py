from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def login_view(request):
    if request.method == "POST":
        tipo = request.POST.get("tipo")

        # CADASTRO
        if tipo == "cadastro":
            nome_completo = request.POST.get("nome_completo")
            email = request.POST.get("email")
            senha = request.POST.get("senha")

            if User.objects.filter(username=email).exists():
                messages.error(request, "Este email já está cadastrado.")
                return redirect("login")

            partes_nome = nome_completo.split(" ", 1)
            first_name = partes_nome[0]
            last_name = partes_nome[1] if len(partes_nome) > 1 else ""

            User.objects.create_user(
                username=email,
                email=email,
                password=senha,
                first_name=first_name,
                last_name=last_name,
            )

            messages.success(request, "Cadastro realizado com sucesso. Faça login.")
            return redirect("login")

        # LOGIN
        elif tipo == "login":
            email = request.POST.get("email")
            senha = request.POST.get("senha")

            user = authenticate(request, username=email, password=senha)

            if user is not None:
                login(request, user)
                return redirect("dashboard")
            else:
                messages.error(request, "Email ou senha inválidos.")
                return redirect("login")

    return render(request, "accounts/login.html")


@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")


def logout_view(request):
    logout(request)
    return redirect("login")
