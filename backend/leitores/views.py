from rest_framework.viewsets import ModelViewSet

from .models import Leitor
from .serializers import LeitorSerializer


class LeitorViewSet(ModelViewSet):
    queryset = Leitor.objects.all()
    serializer_class = LeitorSerializer
