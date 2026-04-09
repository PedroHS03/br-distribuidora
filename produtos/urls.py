from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.urls import path
from produtos import views


urlpatterns = [
    path('', views.home, name='home'),
    # Nova rota que aponta para o seu arquivo login.html
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('sair/', views.sair_da_conta, name='sair'),
    path('produto/<int:id>/', views.produto_detalhe, name='detalhe'), 
    path('perfil/', views.editar_perfil, name='perfil'),
    path('gerenciar/', views.painel_gerente, name='painel_gerente'),
    path('gerenciar/novo/', views.editar_produto, name='produto_novo'),
    path('gerenciar/editar/<int:id>/', views.editar_produto, name='produto_editar'),
]