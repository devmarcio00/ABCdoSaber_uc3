from django.urls import path
from . import views

urlpatterns = [
    path(
        'cadastroTiposAtividade/',
        views.cadastroTiposAtividade,
        name='cadastroTiposAtividade'
    ),
]