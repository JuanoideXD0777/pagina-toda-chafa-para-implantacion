from django import template

register = template.Library()

@register.filter(name='imagen_categoria')
def imagen_categoria(valor_categoria):
    # Diccionario de mapeo: "Texto en BD": "Nombre de la imagen"
    mapeo = {
        'Cafe': 'images/cafe.jpg',
        'Bebida_fria': 'images/bebida_fria.jpg',
        'postre': 'images/postre.jpg',
        'panaderia': 'images/panaderia.jpg',
    }
    
    # Si la categoría no está en el diccionario, devuelve una por defecto
    return mapeo.get(valor_categoria, 'cofi.jpg')