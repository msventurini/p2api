from django.db import models

# Create your models here.
class PowerTool(models.Model):
    marketing_name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    battery_system = models.CharField(max_length=100)
    ano = models.IntegerField()
    tipo = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=6, decimal_places=2)
    imagem = models.URLField(max_length = 500, blank=True, null=True)

    def __str__(self):
        return self.marketing_name
