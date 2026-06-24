from django.db import models

# Create your models here.
class productos (models.Model):
    Nombre = models.CharField(max_length=25)
    precio = models.DecimalField(max_digits=5,decimal_places=2)
    stock = models.BigIntegerField(default=0)
    categoria = models.CharField(max_length=255)
    img_E = models.ImageField(upload_to="productos/", null=True, blank=True)
    
    def __str__(self):
        return f"{self.Nombre}"
    
class clientes(models.Model):
  nombre = models.CharField(max_length=255)
  apellido = models.CharField(max_length=255)
  visitas = models.IntegerField(null=True)
  ultimo_pedido = models.DateField(null=True)
  estado = models.CharField(max_length=255)

  def __str__(self):
    return f"{self.nombre} {self.apellido}"