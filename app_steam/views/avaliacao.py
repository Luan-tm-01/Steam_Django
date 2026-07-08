from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from app_steam.models import Avaliacao 

@login_required
def editar_avaliacao(request, id):
    avaliacao = get_object_or_404(Avaliacao, id=id)

    if request.user.id != avaliacao.usuario.id:
        return redirect('app_steam:detalhar_jogo', id=avaliacao.jogo.id)

    if request.method == 'POST':
        nova_nota = request.POST.get('nota')
        novo_comentario = request.POST.get('comentario')
        
        if nova_nota and novo_comentario:
            avaliacao.nota = nova_nota
            avaliacao.comentario = novo_comentario
            avaliacao.save() 
            
        return redirect('app_steam:detalhar_jogo', id=avaliacao.jogo.id)

    return render(request, 'app_steam/loja/editar_avaliacao.html', {'avaliacao': avaliacao})

@login_required
def deletar_avaliacao(request, id):
    avaliacao = get_object_or_404(Avaliacao, id=id)
    if request.method == 'POST':
        avaliacao.delete()
        
        if request.user.usuario.tipo_usuario == 'DEV':
            return redirect('dashboard_dev')
        
        return redirect('app_steam:detalhar_jogo', id=avaliacao.jogo.id)