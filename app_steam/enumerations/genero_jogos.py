from django.db import models

class GeneroJogos(models.TextChoices):
    ACAO = "ACAO", "Ação"
    AVENTURA = "AVENTURA", "Aventura"
    RPG = "RPG", "RPG"
    FPS = "FPS", "FPS"
    TERROR = "TERROR", "Terror"
    SOBREVIVENCIA = "SOBREVIVENCIA", "Sobrevivência"
    ESPORTE = "ESPORTE", "Esporte"
    CORRIDA = "CORRIDA", "Corrida"
    ESTRATEGIA = "ESTRATEGIA", "Estratégia"
    SIMULACAO = "SIMULACAO", "Simulação"
    MUNDO_ABERTO = "MUNDO_ABERTO", "Mundo Aberto"
    INDIE = "INDIE", "Indie"