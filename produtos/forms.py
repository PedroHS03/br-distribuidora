from django import forms
from .models import Produto, Departamento

class ProdutoForm(forms.ModelForm):
    # Campo extra para criar um departamento novo na hora
    novo_departamento = forms.CharField(
        required=False, 
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ou digite um novo departamento aqui...'}),
        label="Criar Novo Departamento"
    )

    class Meta:
        model = Produto
        fields = ['departamento', 'novo_departamento', 'marca_nome', 'nome', 'descricao', 'preco', 'estoque', 'imagem', 'video', 'permite_negociacao']
        
        widgets = {
            'marca_nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Intelbras'}),
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Furadeira Bosch 12V'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'preco': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'estoque': forms.NumberInput(attrs={'class': 'form-control'}),
            'departamento': forms.Select(attrs={'class': 'form-control'}),
        }