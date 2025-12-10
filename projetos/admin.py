from django.contrib import admin
from .models import Projeto, ImagemProjeto

class ImagemProjetoInline(admin.TabularInline):
    model = ImagemProjeto
    extra = 1  # mostra 1 campo vazio para adicionar mais imagens

class ProjetoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tipo', 'ordem')
    ordering = ('ordem',)
    prepopulated_fields = {"slug": ("titulo",)}
    inlines = [ImagemProjetoInline]

admin.site.register(Projeto, ProjetoAdmin)
admin.site.register(ImagemProjeto)



