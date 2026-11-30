from django.urls import path

from .views import livro_detalhe, livro_lista

urlpatterns = [
    path('', livro_lista, name='livro-lista'),
    path('<int:pk>/', livro_detalhe, name='livro-detalhe'),
]
