from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from app_steam.models import Jogo, Avaliacao
from django.db.models import Count, Sum

@login_required
def dashboard_dev(request):
    if request.user.usuario.tipo_usuario != 'DEV':
        return redirect('home')

    meus_jogos = Jogo.objects.filter(desenvolvedor=request.user.usuario)
    
    dados_jogos = meus_jogos.annotate(
        num_donos=Count('biblioteca'),
        lucro_total=Sum('biblioteca__jogo__preco')
    )

    minhas_avaliacoes = Avaliacao.objects.filter(jogo__desenvolvedor=request.user.usuario).order_by('-id')

    context = {
        'dados_jogos': dados_jogos,
        'minhas_avaliacoes': minhas_avaliacoes
    }
    return render(request, 'app_steam/dev/dashboard.html', context)

