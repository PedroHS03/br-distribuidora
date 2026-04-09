from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.db.models import Q
from .models import Produto, Departamento
from .models import Produto, Departamento, Perfil
from django.contrib.admin.views.decorators import staff_member_required
from .forms import ProdutoForm
from .models import Produto, Departamento, Perfil, ImagemProduto # <-- Adicione ImagemProduto aqui

@login_required(login_url='/login/')
def home(request):
    query = request.GET.get('q', '')
    departamento_id = request.GET.get('departamento', '')
    
    produtos = Produto.objects.all()
    departamentos = Departamento.objects.all()
    
    # Se o usuário pesquisou por texto
    if query:
        produtos = produtos.filter(Q(nome__icontains=query) | Q(descricao__icontains=query))
    
    # Se o usuário clicou em um botão de departamento
    if departamento_id:
        produtos = produtos.filter(departamento_id=departamento_id)
        
    context = {
        'produtos': produtos,
        'departamentos': departamentos,
        'usuario': request.user,
        'query': query,
        'departamento_selecionado': int(departamento_id) if departamento_id else ''
    }
    return render(request, 'home.html', context)

def sair_da_conta(request):
    logout(request)
    return redirect('login')

@login_required(login_url='/login/')
def editar_perfil(request):
    # Procura o perfil do usuário logado. Se não existir, cria um em branco na hora.
    perfil_obj, created = Perfil.objects.get_or_create(usuario=request.user)

    if request.method == 'POST':
        # Pega o número digitado no formulário
        novo_numero = request.POST.get('whatsapp')
        
        # Limpa formatação: deixa apenas os números (remove espaços, traços, etc)
        novo_numero = ''.join(filter(str.isdigit, novo_numero))
        
        # Salva no banco de dados
        perfil_obj.telefone_whatsapp = novo_numero
        perfil_obj.save()
        
        return redirect('home') # Volta para a tela inicial após salvar

    return render(request, 'perfil.html', {'perfil': perfil_obj})

@login_required(login_url='/login/')
def produto_detalhe(request, id):
    produto = get_object_or_404(Produto, id=id)
    return render(request, 'detalhe.html', {'produto': produto})

@staff_member_required(login_url='/login/')
def painel_gerente(request):
    """Lista todos os produtos para o gerente escolher qual editar"""
    produtos = Produto.objects.all().order_by('-id')
    return render(request, 'painel_gerente.html', {'produtos': produtos})

@staff_member_required(login_url='/login/')
def editar_produto(request, id=None):
    if id:
        produto = get_object_or_404(Produto, id=id)
        titulo = f"Editando: {produto.nome}"
    else:
        produto = None
        titulo = "Cadastrar Novo Produto"

    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES, instance=produto)
        if form.is_valid():
            # Salva o produto (mas sem cometer no banco ainda para podermos ajustar o departamento)
            produto_salvo = form.save(commit=False)
            
            # Lógica do Novo Departamento
            novo_dep_nome = form.cleaned_data.get('novo_departamento')
            if novo_dep_nome:
                # Cria o departamento se não existir ou pega o existente
                novo_dep, created = Departamento.objects.get_or_create(nome=novo_dep_nome)
                produto_salvo.departamento = novo_dep
            
            produto_salvo.save()
            
            # Galeria de fotos (continua igual)
            imagens_extras = request.FILES.getlist('imagens_galeria')
            for img in imagens_extras:
                ImagemProduto.objects.create(produto=produto_salvo, imagem=img)
                
            return redirect('painel_gerente')
    else:
        form = ProdutoForm(instance=produto)

    return render(request, 'form_produto.html', {'form': form, 'titulo': titulo, 'produto': produto})