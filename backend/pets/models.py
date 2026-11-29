from django.db import models

from tutores.models import Tutor


class Pet(models.Model):
    ESPECIES = [
        ('CAO', 'Cão'),
        ('GATO', 'Gato'),
        ('OUTRO', 'Outro'),
    ]

    nome = models.CharField(max_length=80)
    especie = models.CharField(max_length=10, choices=ESPECIES)
    peso = models.DecimalField(max_digits=5, decimal_places=2)
    data_nascimento = models.DateField(null=True, blank=True)
    # FK no Pet (lado "muitos"): um tutor pode ter vários pets,
    # mas cada pet pertence a um único tutor (1:N).
    tutor = models.ForeignKey(Tutor, on_delete=models.PROTECT, related_name='pets')

    def __str__(self):
        return self.nome
