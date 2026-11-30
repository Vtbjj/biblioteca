from django.db import models


class Livro(models.Model):
    GENEROS = [
        ('FICCAO', 'Ficcao'),
        ('TECNICO', 'Tecnico'),
        ('DIDATICO', 'Didatico'),
    ]

    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=8, choices=GENEROS)
    ano_publicacao = models.PositiveIntegerField()

    class Meta:
        ordering = ['titulo']

    def __str__(self):
        return self.titulo
