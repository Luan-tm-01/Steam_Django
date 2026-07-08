from django.shortcuts import render, redirect
from app_steam.models import Jogo


def home(request):
    query = request.GET.get('q')

    if query:
        jogos = Jogo.objects.filter(nome__icontains=query)
    else:
        jogos = Jogo.objects.all()

    return render(request, 'app_steam/loja/listar.html', {'jogos': jogos, 'query': query})
