from django.db import models
from django.core.exceptions import ValidationError

from leitores.models import Leitor
from livros.models import Livro


class Emprestimo(models.Model):
    leitor = models.ForeignKey(Leitor, on_delete=models.CASCADE, related_name='emprestimos')
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE, related_name='emprestimos')
    data_emprestimo = models.DateField(auto_now_add=True)
    data_devolucao = models.DateField(blank=True, null=True)

    class Meta:
        ordering = ['-data_emprestimo']

    def clean(self):
        if self.data_devolucao and self.data_devolucao < self.data_emprestimo:
            raise ValidationError({'data_devolucao': 'A data de devolucao nao pode ser anterior ao emprestimo.'})

    def __str__(self):
        return f'{self.leitor} - {self.livro}'
