from rest_framework import serializers

try:
    from productos.models import Producto
except ImportError:
    # Importación alternativa
    import sys
    import os
    sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
    from productos.models import Producto

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = '__all__'