from django.contrib import admin
from .models import Produto, ImagemProduto

class ImagemProdutoInline(admin.TabularInline):
    model = ImagemProduto
    extra = 1

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'estoque', 'permite_negociacao')
    search_fields = ('nome', 'descricao')
    list_filter = ('permite_negociacao',)
    inlines = [ImagemProdutoInline]