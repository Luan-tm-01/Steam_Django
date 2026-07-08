from django import forms
from app_steam.models import Jogo

class JogoForm(forms.ModelForm):
    class Meta:
        model = Jogo
        # Liste aqui todos os campos que você quer no formulário
        fields = ['nome', 'descricao', 'preco', 'genero', 'tamanho_gb', 'data_lancamento']
        # Adiciona uma classe CSS para combinar com seu estilo
        widgets = {
            'nome': forms.TextInput(attrs={'style': 'width:100%; margin-bottom:10px; padding:10px;'}),
            'descricao': forms.Textarea(attrs={'style': 'width:100%; margin-bottom:10px; padding:10px;'}),
            'preco': forms.NumberInput(attrs={'style': 'width:100%; margin-bottom:10px; padding:10px;'}),
            'genero': forms.Select(attrs={'style': 'width:100%; margin-bottom:10px; padding:10px;'}),
            'tamanho_gb': forms.NumberInput(attrs={'style': 'width:100%; margin-bottom:10px; padding:10px;'}),
            'data_lancamento': forms.DateInput(attrs={'type': 'date', 'style': 'width:100%; margin-bottom:10px; padding:10px;'}),
        }