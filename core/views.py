from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Lote, Campanha, Pedido

def index(request):
    campanha = Campanha.objects.first()
    lote_ativo = Lote.objects.filter(status='ativo').first()

    total_vendido = 0
    meta_total = 0

    if campanha:
        lotes = Lote.objects.filter(campanha=campanha)
        total_vendido = sum(lote.vendido for lote in lotes)
        meta_total = campanha.quantidade_total

        return render(request, 'index.html', {
            'campanha': campanha,
            'lote_ativo': lote_ativo,
            'total_vendido': total_vendido,
            'meta_total': meta_total,
        })
    

def lotes(request):
    if request.method == 'POST':
        campanha_id = request.POST.get('campanha')
        nome = request.POST.get('nome')
        quantidade = request.POST.get('quantidade')
        preco_litro = request.POST.get('preco_litro')
        status = request.POST.get('status')

        campanha = Campanha.objects.get(id=campanha_id)


        if status == 'ativo':
            ja_existe_lote_ativo = Lote.objects.filter(
                campanha=campanha,
                status='ativo'
            ).exists()

            if ja_existe_lote_ativo:
                messages.error(request, 'Já existe um lote ativo para esta campanha.')
                return redirect('lotes')
            
            
        Lote.objects.create(
            campanha=campanha,
            nome=nome,
            quantidade=quantidade,
            preco_litro=preco_litro,
            status=status
        )

    
        messages.success(request, 'Lote cadastrado com sucesso')
        return redirect('lotes')

    lotes = Lote.objects.all()
    campanhas = Campanha.objects.all()

    return render(request, 'lotes.html', {
        'lotes': lotes,
        'campanhas': campanhas
    })

def verificar_lotes(request):
    lotes_ativos = Lote.objects.filter(status='ativo')

    for lote in lotes_ativos:
        lote.verificar_e_trocar_lote()

        messages.success(request, 'Verificação de lotes realizada com sucesso.')
        return redirect('lotes')

def dashboard(request):
    campanha = Campanha.objects.first()
    lote_ativo = Lote.objects.filter(status='ativo').first()
    lotes = Lote.objects.all()
    pedidos_recentes = Pedido.objects.all().order_by('-data_pedido')[:5]

    total_vendido = sum(lote.vendido for lote in lotes)
    meta_total = campanha.quantidade_total if campanha else 0

    faturamento_parcial = sum(
        lote.vendido * lote.preco_litro for lote in lotes
    )

    return render(request, 'dashboard.html', {
        'campanha': campanha,
        'lote_ativo': lote_ativo,
        'total_vendido': total_vendido,
        'meta_total': meta_total,
        'faturamento_parcial': faturamento_parcial,
        'lotes': lotes,
        'pedidos_recentes': pedidos_recentes,
    })

def campanhas(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        produto = request.POST.get('produto')
        quantidade_total = request.POST.get('quantidade_total')
        data_inicio = request.POST.get('data_inicio')
        data_fim = request.POST.get('data_fim')

        Campanha.objects.create(
            nome=nome,
            produto=produto,
            quantidade_total=quantidade_total,
            data_inicio=data_inicio,
            data_fim=data_fim
        )

        messages.success(request, 'Campanha cadastrada com sucesso.')
        return redirect('campanhas')
    
    campanhas = Campanha.objects.all()

    return render(request, 'campanhas.html', {
        'campanhas': campanhas
    })

def comprar(request):
    lote_ativo = Lote.objects.filter(status='ativo').first()

    if request.method == 'POST':
        nome_cliente = request.POST.get('nome_cliente')
        email_cliente = request.POST.get('email_cliente')
        quantidade_litros = int(request.POST.get('quantidade_litros'))

        valor_total = quantidade_litros * lote_ativo.preco_litro

        Pedido.objects.create(
            nome_cliente=nome_cliente,
            email_cliente=email_cliente,
            lote=lote_ativo,
            quantidade_litros=quantidade_litros,
            valor_total=valor_total
        )

        lote_ativo.vendido += quantidade_litros
        lote_ativo.save()

        lote_ativo.verificar_e_trocar_lote()

        messages.success(request, 'Pedido realizado com sucesso')
        return redirect('comprar')
    
    return render(request, 'comprar.html', {
        'lote_ativo': lote_ativo
    })

def campanha(request):
    campanha = Campanha.objects.first()
    lote_ativo = Lote.objects.filter(status='ativo').first()

    total_vendido = 0
    meta_total = 0

    if campanha:
        lotes = Lote.objects.filter(campanha=campanha)
        total_vendido = sum(lote.vendido for lote in lotes)
        meta_total = campanha.quantidade_total

    return render(request, 'campanha.html', {
        'campanha': campanha,
        'lote_ativo': lote_ativo,
        'total_vendido': total_vendido,
        'meta_total': meta_total,
    })