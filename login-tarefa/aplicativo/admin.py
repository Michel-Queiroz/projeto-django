from django.contrib import admin
from .models import *
# Register your models here.
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display=('nome_cliente','telefone_cliente','email_cliente')
    list_filter=('nome_cliente','telefone_cliente','email_cliente')
    search_fields=('nome_cliente','telefone_cliente','email_cliente')
@admin.register(Doce)
class DoceAdmin(admin.ModelAdmin):
    list_display=('nome_doce','descricao_doce')
    list_filter=('nome_doce','descricao_doce')
    search_fields=('nome_doce',)
