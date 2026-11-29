from rest_framework import serializers

from .models import Tutor


class TutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tutor
        fields = ['id', 'nome', 'telefone', 'data_cadastro', 'ativo']
        read_only_fields = ['data_cadastro']
