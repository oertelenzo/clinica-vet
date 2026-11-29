from django.db import models

from pets.models import Pet


class Consulta(models.Model):
    STATUS = [
        ('AGENDADA', 'Agendada'),
        ('REALIZADA', 'Realizada'),
        ('CANCELADA', 'Cancelada'),
    ]

    data = models.DateField()
    motivo = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    status = models.CharField(max_length=10, choices=STATUS, default='AGENDADA')
    # FK na Consulta (lado "muitos"): um pet passa por várias consultas ao longo
    # da vida, mas cada consulta é de um único pet (1:N).
    pet = models.ForeignKey(Pet, on_delete=models.PROTECT, related_name='consultas')

    def __str__(self):
        return f'{self.pet} - {self.data}'
