from django.db import models


class Tutor(models.Model):
    nome = models.CharField(max_length=120)
    telefone = models.CharField(max_length=20)
    data_cadastro = models.DateField(auto_now_add=True)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome
