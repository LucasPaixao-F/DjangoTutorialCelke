from django.contrib.auth.models import Group, Permission, User
from django.test import TestCase
from django.urls import reverse

from .models import FichaDND


class FichaDNDTests(TestCase):
    def setUp(self):
        self.senha = "Teste@12345"

        self.jogador = User.objects.create_user(
            username="jogador@teste.com",
            email="jogador@teste.com",
            password=self.senha,
            first_name="Jogador",
        )

        self.outro_jogador = User.objects.create_user(
            username="outro@teste.com",
            email="outro@teste.com",
            password=self.senha,
            first_name="Outro",
        )

        self.mestre = User.objects.create_user(
            username="mestre@teste.com",
            email="mestre@teste.com",
            password=self.senha,
            first_name="Mestre",
        )

        grupo_mestres = Group.objects.create(name="Mestres")

        permissoes = Permission.objects.filter(
            content_type__app_label="fichas",
            codename__in=[
                "view_fichadnd",
                "change_fichadnd",
            ],
        )

        grupo_mestres.permissions.set(permissoes)
        self.mestre.groups.add(grupo_mestres)

        self.ficha = FichaDND.objects.create(
            jogador=self.jogador,
            nome_personagem="Arthas",
            raca="Humano",
            classe="Paladino",
            nivel=5,
        )

    def dados_da_ficha(self, **alteracoes):
        dados = {
            "nome_personagem": "Arthas",
            "raca": "Humano",
            "classe": "Paladino",
            "nivel": 5,
            "forca": 16,
            "destreza": 10,
            "constituicao": 14,
            "inteligencia": 10,
            "sabedoria": 12,
            "carisma": 16,
            "pontos_vida_atual": 40,
            "pontos_vida_maximo": 45,
            "classe_armadura": 18,
        }

        dados.update(alteracoes)
        return dados

    def test_ficha_exige_login(self):
        resposta = self.client.get(reverse("fichas:minha_ficha"))

        self.assertEqual(resposta.status_code, 302)
        self.assertIn("/", resposta.url)

    def test_jogador_consegue_salvar_propria_ficha(self):
        self.client.login(
            username=self.jogador.username,
            password=self.senha,
        )

        resposta = self.client.post(
            reverse("fichas:minha_ficha"),
            self.dados_da_ficha(nivel=6),
        )

        self.assertRedirects(
            resposta,
            reverse("fichas:minha_ficha"),
        )

        self.ficha.refresh_from_db()

        self.assertEqual(self.ficha.nivel, 6)
        self.assertEqual(self.ficha.nome_personagem, "Arthas")

    def test_usuarios_possuem_fichas_independentes(self):
        self.client.login(
            username=self.outro_jogador.username,
            password=self.senha,
        )

        self.client.get(reverse("fichas:minha_ficha"))

        ficha_outro = FichaDND.objects.get(jogador=self.outro_jogador)

        self.assertNotEqual(ficha_outro.id, self.ficha.id)
        self.assertEqual(self.ficha.jogador, self.jogador)

    def test_jogador_nao_acessa_area_do_mestre(self):
        self.client.login(
            username=self.jogador.username,
            password=self.senha,
        )

        resposta = self.client.get(reverse("fichas:area_mestre"))

        self.assertEqual(resposta.status_code, 403)

    def test_mestre_visualiza_fichas(self):
        self.client.login(
            username=self.mestre.username,
            password=self.senha,
        )

        resposta = self.client.get(reverse("fichas:area_mestre"))

        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Arthas")
        self.assertContains(resposta, "jogador@teste.com")

    def test_mestre_edita_ficha_do_jogador(self):
        self.client.login(
            username=self.mestre.username,
            password=self.senha,
        )

        resposta = self.client.post(
            reverse(
                "fichas:editar_ficha_mestre",
                args=[self.ficha.id],
            ),
            self.dados_da_ficha(
                nome_personagem="Arthas Menethil",
                nivel=7,
            ),
        )

        self.assertRedirects(
            resposta,
            reverse("fichas:area_mestre"),
        )

        self.ficha.refresh_from_db()

        self.assertEqual(
            self.ficha.nome_personagem,
            "Arthas Menethil",
        )
        self.assertEqual(self.ficha.nivel, 7)
