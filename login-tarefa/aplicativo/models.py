from django.db import models

# Create your models here.
class Cliente(models.Model):
    nome_cliente=models.CharField(max_length=200)
    telefone_cliente=models.CharField(max_length=20)
    email_cliente=models.EmailField(max_length=150)
    class Meta:
        verbose_name="Cliente"
        verbose_name_plural="Clientes"
class Doce(models.Model):
    nome_doce=models.CharField(max_length=200)
    descricao_doce=models.TextField(max_length=20)
    
    class Meta:
        verbose_name="Doce"
        verbose_name_plural="Doces"

