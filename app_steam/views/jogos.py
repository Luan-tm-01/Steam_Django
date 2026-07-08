from django.shortcuts import render, get_object_or_404, redirect
from app_steam.models import Jogo, Biblioteca, Avaliacao 
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from app_steam.forms import JogoForm

def detalhar_jogo(request, id):
    jogo = get_object_or_404(Jogo, id=id)
    jogo_na_biblioteca = False

    if request.user.is_authenticated:
        jogo_na_biblioteca = Biblioteca.objects.filter(usuario=request.user, jogo=jogo).exists()
        
        if request.method == 'POST':
            nota_digitada = request.POST.get('nota')
            comentario_digitado = request.POST.get('comentario')
            
            if nota_digitada and comentario_digitado:

                Avaliacao.objects.create(
                    usuario=request.user,
                    jogo=jogo,
                    nota=nota_digitada,
                    comentario=comentario_digitado
                )
                return redirect('app_steam:detalhar_jogo', id=jogo.id)
            
    avaliacoes = Avaliacao.objects.filter(jogo=jogo).order_by('-id')

    context = {
        'jogo': jogo,
        'jogo_na_biblioteca': jogo_na_biblioteca,
        'avaliacoes': avaliacoes 
    }
    
    return render(request, 'app_steam/loja/detalhar_jogo.html', context)

@login_required
def editar_jogo(request, jogo_id):
    jogo = get_object_or_404(Jogo, id=jogo_id)
    
    if jogo.desenvolvedor != request.user.usuario:
        return HttpResponseForbidden("Você não tem permissão para editar este jogo.")
    
    if request.method == 'POST':
        jogo.nome = request.POST.get('nome')
        jogo.preco = request.POST.get('preco')
        jogo.save()
        return redirect('dashboard_dev')
        
    return render(request, 'app_steam/jogos/editar.html', {'jogo': jogo})

@login_required
def deletar_jogo(request, jogo_id):
    jogo = get_object_or_404(Jogo, id=jogo_id)
    
    if jogo.desenvolvedor != request.user.usuario:
        return HttpResponseForbidden("Você não tem permissão para deletar este jogo.")
    
    if request.method == 'POST':
        jogo.delete()
        return redirect('dashboard_dev')
        
    return render(request, 'app_steam/jogos/confirmar_deletar.html', {'jogo': jogo})


@login_required
def adicionar_jogo(request):
    if request.method == 'POST':
        form = JogoForm(request.POST)
        if form.is_valid():
            novo_jogo = form.save(commit=False)
            novo_jogo.desenvolvedor = request.user.usuario
            novo_jogo.save()
            return redirect('app_steam:dashboard_dev')
    else:
        form = JogoForm()
    
    return render(request, 'app_steam/jogos/adicionar.html', {'form': form})