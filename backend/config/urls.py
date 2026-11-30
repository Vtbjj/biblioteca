"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import SimpleRouter
from django.http import JsonResponse

from leitores.views import LeitorViewSet
from emprestimos.views import EmprestimoViewSet

router = SimpleRouter()
router.register(r'leitores', LeitorViewSet, basename='leitor')
router.register(r'emprestimos', EmprestimoViewSet, basename='emprestimo')


def inicio(request):
    return JsonResponse({
        'mensagem': 'API da Biblioteca',
        'rotas': {
            'livros': '/api/livros/',
            'leitores': '/api/leitores/',
            'emprestimos': '/api/emprestimos/',
            'emprestimos_ativos': '/api/emprestimos/ativos/',
            'admin': '/admin/',
        },
    })


urlpatterns = [
    path('', inicio, name='inicio'),
    path('admin/', admin.site.urls),
    path('api/livros/', include('livros.urls')),
    path('api/', include(router.urls)),
]
