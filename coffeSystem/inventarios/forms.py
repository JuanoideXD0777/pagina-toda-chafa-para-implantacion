from django import forms
from .models import productos, clientes

class ProductoForm(forms.ModelForm):
    class Meta:
        model = productos
        # Incluimos los campos que el usuario puede editar, incluyendo la nueva imagen
        fields = ['Nombre', 'precio', 'stock', 'categoria', 'img_E']

class ClientesForm(forms.ModelForm):
    class Meta:
        model = clientes
        fields = ['nombre', 'apellido', 'visitas', 'ultimo_pedido', 'estado']