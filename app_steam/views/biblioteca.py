from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from app_steam.models import Biblioteca, Jogo

@login_required(login_url=reverse_lazy("login"))
def listar(request):
    jogos = Biblioteca.objects.filter(usuario=request.user)
    
    nome_filtro = request.GET.get('nome')
    data_filtro = request.GET.get('data')
    
    if nome_filtro:
        jogos = jogos.filter(jogo__nome__icontains=nome_filtro)
        
    if data_filtro:
        jogos = jogos.filter(data_aquisicao=data_filtro)
        
    return render(request, 'app_steam/biblioteca/listar.html', {'jogos': jogos})

def ler(request, id):
    jogo = Biblioteca.objects.get(id=id)
    contexto = {
        "jogo": jogo
    }

    return render(request, "app_steam/biblioteca/ler.html", contexto)

def deletar(request,id):
    jogo = get_object_or_404(Biblioteca,id=id)
    try:
        if request.method == 'POST':
            confirmacao_jogo_id = request.POST.get('jogo_id')
            if int(confirmacao_jogo_id) == id:
                jogo.delete()
                return redirect('app_steam:biblioteca_listar')
            raise ValueError(f'ID de confirmação e deleção não confere')
        
        else:
            contexto = {
                'jogo' : jogo
            }
            return render(request,'app_steam/biblioteca/remover.html',contexto)
    except Exception as ex:
        contexto = {}
        print(ex)
        return render(request,'app_steam/biblioteca/listar.html',contexto)

@login_required
def adicionar(request, id):

    jogo = get_object_or_404(Jogo, id=id)

    Biblioteca.objects.get_or_create(
        usuario=request.user,
        jogo=jogo
    )

    return redirect("app_steam:biblioteca_listar")
