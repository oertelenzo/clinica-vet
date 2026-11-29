from django.db.models import Count, Q
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from pets.models import Pet

from .models import Consulta
from .serializers import ConsultaSerializer


class ConsultaViewSet(viewsets.ModelViewSet):
    queryset = Consulta.objects.select_related('pet').order_by('-data')
    serializer_class = ConsultaSerializer

    @action(detail=False, methods=['get'])
    def agendadas(self, request):
        """GET /api/consultas/agendadas/ -> só as consultas com status AGENDADA."""
        dados = self.get_serializer(self.get_queryset().filter(status='AGENDADA'), many=True)
        return Response(dados.data)

    @action(detail=False, methods=['get'])
    def resumo(self, request):
        """GET /api/consultas/resumo/ -> por pet: total de consultas e quantas agendadas."""
        pets = Pet.objects.annotate(
            total=Count('consultas'),
            agendadas=Count('consultas', filter=Q(consultas__status='AGENDADA')),
        ).order_by('nome')
        return Response([
            {'pet': p.nome, 'total_consultas': p.total, 'agendadas': p.agendadas}
            for p in pets
        ])
