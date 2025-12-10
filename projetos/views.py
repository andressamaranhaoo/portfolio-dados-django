from rest_framework.viewsets import ReadOnlyModelViewSet
from .models import Projeto
from .serializers import ProjetoSerializer

class ProjetoViewSet(ReadOnlyModelViewSet):
    queryset = Projeto.objects.all().order_by('ordem', 'criado_em')
    serializer_class = ProjetoSerializer
    
