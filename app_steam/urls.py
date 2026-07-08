from django.urls import path
from app_steam.views import *

app_name = "app_steam"

urlpatterns = [
   path("", home, name="home"),
   path('jogo/<int:id>/', jogos.detalhar_jogo, name='detalhar_jogo'),
   path('avaliacao/<int:id>/editar/', avaliacao.editar_avaliacao, name='editar_avaliacao'),
   path('avaliacao/<int:id>/deletar/', avaliacao.deletar_avaliacao, name='deletar_avaliacao'),
   path('jogo/editar/<int:jogo_id>/', jogos.editar_jogo, name='editar_jogo'),
   path('jogo/deletar/<int:jogo_id>/', jogos.deletar_jogo, name='deletar_jogo'),
   path('jogo/adicionar/', jogos.adicionar_jogo, name='adicionar_jogo'),
   path('dev/dashboard/', dev.dashboard_dev, name='dashboard_dev'),
   path("biblioteca/ler/<int:id>/", biblioteca.ler, name="biblioteca_ler"),
   path("biblioteca/listar/", biblioteca.listar, name="biblioteca_listar"),
   path("biblioteca/remover/<int:id>/", biblioteca.deletar, name="biblioteca_remover"),
   path("biblioteca/adicionar/<int:id>/", biblioteca.adicionar, name="biblioteca_adicionar"),
]
