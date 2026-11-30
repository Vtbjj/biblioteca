from django.contrib import admin

from .models import Emprestimo


@admin.register(Emprestimo)
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = ('leitor', 'livro', 'data_emprestimo', 'data_devolucao', 'status')
    list_filter = ('status', 'data_emprestimo', 'data_devolucao')
    search_fields = ('leitor__nome', 'livro__titulo')
