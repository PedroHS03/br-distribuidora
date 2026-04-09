from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from produtos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('produtos.urls')),
    path('perfil/', views.editar_perfil, name='perfil'),
]

# Essa linha é a mágica que faz as imagens aparecerem no modo de desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)