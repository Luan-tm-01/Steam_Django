from django.db import models

class TipoUsuario(models.TextChoices):
    PADRAO = "PADRAO", "Usuário Padrão"
    DEV = "DEV", "Desenvolvedor"