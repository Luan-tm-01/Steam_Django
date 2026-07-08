from django.contrib.auth.models import User
from .base_model import *
from app_steam.enumerations import TipoUsuario

class Usuario(BaseModel):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    tipo_usuario = models.CharField(
        max_length=20,
        choices= TipoUsuario.choices,
        default= TipoUsuario.PADRAO
    )

    bio = models.TextField(blank=True)

    def __str__(self):
        return f'{self.user} | {self.tipo_usuario}'
    