from .base_model import *
from django.contrib.auth.models import User
from app_steam.models import Jogo
from django.core.validators import MinValueValidator, MaxValueValidator

class Avaliacao(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    jogo = models.ForeignKey(
        Jogo,
        on_delete=models.CASCADE
    )

    nota = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(10)])

    comentario = models.TextField()

    def __str__(self):
        return f'{self.usuario} | {self.jogo} | {self.nota}'