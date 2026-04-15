from django.shortcuts import render

def home(request):
    """Vista principal (home) de bienvenida"""
    context = {
        'site_name': 'TechShop - Tu tienda de tecnología',
        'tagline': 'Descubre los mejores productos tecnológicos a los mejores precios',
    }
    return render(request, 'core/home.html', context)
