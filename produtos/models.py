from django.db import models

class Departamento(models.Model):
    nome = models.CharField(max_length=100, help_text="Ex: Informática, Redes, Segurança")

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = 'Departamento'
        verbose_name_plural = 'Departamentos'

class Produto(models.Model):
    # Conectando o produto ao departamento
    departamento = models.ForeignKey(Departamento, on_delete=models.SET_NULL, null=True, blank=True, related_name='produtos')
    marca_nome = models.CharField(max_length=100, blank=True, null=True, help_text="Ex: Intelbras, Dell, Kingston")
    nome = models.CharField(max_length=255, help_text="Ex: PC Desktop Intel Core i5")
    descricao = models.TextField(help_text="Especificações técnicas do equipamento")
    preco = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço (R$)")
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True)
    video = models.FileField(upload_to='produtos/videos/', blank=True, null=True, help_text="Vídeo curto do produto (máx 30s)")
    estoque = models.IntegerField(default=1)
    permite_negociacao = models.BooleanField(
        default=True, 
        verbose_name="Negociar via WhatsApp"
    )

    def __str__(self):
        return self.nome
        
    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'

class ImagemProduto(models.Model):
    produto = models.ForeignKey(Produto, related_name='galeria', on_delete=models.CASCADE)
    imagem = models.ImageField(upload_to='produtos/galeria/')

    def __str__(self):
        return f"Imagem da galeria de {self.produto.nome}"

class ConfiguracaoCapa(models.Model):
    nome_promocao = models.CharField(max_length=100, verbose_name="Nome da Campanha")
    capa_login = models.ImageField(upload_to='capas_login/', verbose_name="Imagem de Fundo da Tela de Login")
    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Capa Ativa: {self.nome_promocao}"

    class Meta:
        verbose_name = 'Configuração de Capa'
        verbose_name_plural = 'Configurações de Capa'
        
from django.contrib.auth.models import User

# ... (seus outros modelos Produto, Departamento, etc. continuam aqui em cima) ...

class Perfil(models.Model):
    # Conecta este perfil ao usuário oficial do sistema (Carlos, José, etc)
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    telefone_whatsapp = models.CharField(
        max_length=20, 
        blank=True, 
        null=True, 
        help_text="Apenas números, com DDD. Ex: 5563999999999"
    )

    def __str__(self):
        return f"Perfil de {self.usuario.username}"