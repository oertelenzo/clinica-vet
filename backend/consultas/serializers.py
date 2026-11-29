from rest_framework import serializers

from .models import Consulta


class ConsultaSerializer(serializers.ModelSerializer):
    pet_nome = serializers.CharField(source='pet.nome', read_only=True)

    class Meta:
        model = Consulta
        fields = ['id', 'data', 'motivo', 'valor', 'status', 'pet', 'pet_nome']

    def validate(self, dados):
        # Regra de negócio: um pet não pode ter 2 consultas ativas no mesmo dia.
        pet = dados.get('pet') or (self.instance.pet if self.instance else None)
        data = dados.get('data') or (self.instance.data if self.instance else None)
        status_novo = dados.get('status', self.instance.status if self.instance else 'AGENDADA')
        if pet and data and status_novo != 'CANCELADA':
            outras = Consulta.objects.filter(pet=pet, data=data).exclude(status='CANCELADA')
            if self.instance:
                outras = outras.exclude(pk=self.instance.pk)
            if outras.exists():
                raise serializers.ValidationError('Este pet já tem uma consulta nesta data.')
        return dados
