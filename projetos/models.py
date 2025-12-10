from django.db import models

class Projeto(models.Model):
    TIPO_CHOICES = [
        ("ml", "Machine Learning"),
        ("etl", "ETL / Engenharia de Dados"),
        ("api", "API / Backend"),
        ("estatistica", "Automação Estatística"),
        ("interface", "Interfaces / Apps"),
        ("portfolio", "Portfólio / Site"),
    ]

    titulo = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)

    resumo = models.CharField(max_length=300)
    problema = models.TextField()
    solucao = models.TextField()
    tecnicas = models.TextField()
    ferramentas = models.TextField()
    resultados = models.TextField()

    link_github = models.URLField(blank=True)
    link_demo = models.URLField(blank=True)

    imagem = models.ImageField(upload_to='projetos/', blank=True, null=True)  

    ordem = models.IntegerField(default=0)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo
    
class ImagemProjeto(models.Model):
    projeto = models.ForeignKey(
        Projeto,
        related_name='imagens',
        on_delete=models.CASCADE
    )
    imagem = models.ImageField(upload_to='projetos/')
    legenda = models.CharField(max_length=200, blank=True)

    ordem = models.IntegerField(default=0)

    def __str__(self):
        return f"Imagem de {self.projeto.titulo} ({self.ordem})"
    