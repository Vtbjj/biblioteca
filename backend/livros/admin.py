from django.contrib import admin

from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'isbn', 'ano_publicacao', 'quantidade')
    search_fields = ('titulo', 'autor', 'isbn')
