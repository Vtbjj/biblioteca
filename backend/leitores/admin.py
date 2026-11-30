from django.contrib import admin

from .models import Leitor


@admin.register(Leitor)
class LeitorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'telefone', 'cadastrado_em')
    search_fields = ('nome', 'email')
