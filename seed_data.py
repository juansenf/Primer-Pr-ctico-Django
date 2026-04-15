from shop.models import Product

# Crear productos de ejemplo
products = [
    {
        'name': 'iPhone 15 Pro',
        'description': 'Smartphone de última generación con cámara de 48MP y procesador A17 Pro.',
        'price': 1299.99,
        'stock': 15,
        'category': 'Smartphones'
    },
    {
        'name': 'MacBook Pro 16 pulgadas',
        'description': 'Laptop profesional con chip M3 Max, 36GB RAM y 1TB SSD.',
        'price': 2499.99,
        'stock': 8,
        'category': 'Laptops'
    },
    {
        'name': 'AirPods Pro 2',
        'description': 'Auriculares inalámbricos con cancelación de ruido activa.',
        'price': 249.99,
        'stock': 30,
        'category': 'Accesorios'
    },
]

for p in products:
    Product.objects.create(**p)
print('Productos creados exitosamente')
