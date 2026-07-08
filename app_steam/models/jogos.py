from .base_model import *
from app_steam.enumerations import GeneroJogos
from app_steam.models import Usuario

class Jogo(BaseModel):
    nome = models.CharField(max_length=100)

    descricao = models.TextField(
        verbose_name= "Descrição"
    )

    preco = models.DecimalField(
        verbose_name= "Preço",
        max_digits=8,
        decimal_places=2
    )

    genero = models.CharField(
        verbose_name= "Gênero",
        max_length=30,
        choices= GeneroJogos.choices
    )

    tamanho_gb = models.FloatField(
        verbose_name= "Tamanho (GB)"
    )

    data_lancamento = models.DateField(
        verbose_name="Data de Lançamento"
    )

    # Adicionar Imagem dos Jogos

    desenvolvedor = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        limit_choices_to={
            'tipo_usuario': 'DEV'
        }
    )

    def __str__(self):
        return f'{self.nome}'