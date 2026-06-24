from django import forms
from .models import productos

class ProductoForm(forms.ModelForm):
    class Meta:
        model = productos
        # Incluimos los campos que el usuario puede editar, incluyendo la nueva imagen
        fields = ['Nombre', 'precio', 'stock', 'categoria', 'img_E']