from rest_framework import serializers

from .models import Pet


class PetSerializer(serializers.ModelSerializer):
    tutor_nome = serializers.CharField(source='tutor.nome', read_only=True)

    class Meta:
        model = Pet
        fields = ['id', 'nome', 'especie', 'peso', 'data_nascimento', 'tutor', 'tutor_nome']

    def validate_peso(self, valor):
        if valor <= 0:
            raise serializers.ValidationError('O peso deve ser maior que zero.')
        return valor
