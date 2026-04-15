from django.shortcuts import render, get_object_or_404
from .models import Product

def product_list(request):
    """Vista que muestra el listado de productos"""
    products = Product.objects.filter(is_active=True)
    context = {
        'products': products,
        'page_title': 'Catálogo de Productos',
    }
    return render(request, 'shop/product_list.html', context)

def product_detail(request, pk):
    """Vista que muestra el detalle de un producto específico"""
    product = get_object_or_404(Product, pk=pk, is_active=True)
    related_products = Product.objects.filter(
        category=product.category, 
        is_active=True
    ).exclude(pk=pk)[:4]
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'shop/product_detail.html', context)
