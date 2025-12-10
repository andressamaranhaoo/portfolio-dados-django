from rest_framework import serializers
from .models import Projeto, ImagemProjeto

class ImagemProjetoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImagemProjeto
        fields = ['id', 'imagem', 'legenda', 'ordem']


class ProjetoSerializer(serializers.ModelSerializer):
    imagens = ImagemProjetoSerializer(many=True, read_only=True)

    class Meta:
        model = Projeto
        fields = [
            'id',
            'titulo',
            'slug',
            'tipo',
            'resumo',
            'problema',
            'solucao',
            'tecnicas',
            'ferramentas',
            'resultados',
            'link_github',
            'link_demo',
            'ordem',
            'imagens',  # lista de imagens relacionadas
        ]
        