from .base_model import *
from django.contrib.auth.models import User
from app_steam.models import Jogo

class Biblioteca(BaseModel):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    jogo = models.ForeignKey(
        Jogo,
        on_delete=models.CASCADE
    )

    data_aquisicao = models.DateField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ('usuario', 'jogo')

    def __str__(self):
        return f'{self.jogo}'