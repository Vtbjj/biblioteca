from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import Emprestimo
from .serializers import EmprestimoSerializer


class EmprestimoViewSet(ModelViewSet):
    queryset = Emprestimo.objects.all()
    serializer_class = EmprestimoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        status_param = self.request.query_params.get('status')
        if status_param:
            status_param = status_param.upper()
            if status_param in ('EMPRESTADO', 'DEVOLVIDO'):
                queryset = queryset.filter(status=status_param)
        return queryset

    @action(detail=False, methods=['get'], url_path='ativos')
    def ativos(self, request):
        emprestimos = Emprestimo.objects.filter(status='EMPRESTADO')
        serializer = self.get_serializer(emprestimos, many=True)
        return Response(serializer.data)
