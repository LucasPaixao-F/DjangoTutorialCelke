from django.urls import path

from .views import area_mestre
from .views import editar_ficha_mestre
from .views import minha_ficha

app_name = "fichas"

urlpatterns = [
    path(
        "minha/",
        minha_ficha,
        name="minha_ficha",
    ),
    path(
        "mestre/",
        area_mestre,
        name="area_mestre",
    ),
    path(
        "mestre/<int:ficha_id>/editar/",
        editar_ficha_mestre,
        name="editar_ficha_mestre",
    ),
]
