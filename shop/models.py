from django.db import models

class Product(models.Model):
    """Modelo para productos del e-commerce"""
    name = models.CharField(max_length=200, verbose_name="Nombre del producto")
    description = models.TextField(blank=True, verbose_name="Descripción")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    stock = models.IntegerField(default=0, verbose_name="Stock disponible")
    category = models.CharField(
        max_length=100, 
        default="General",
        verbose_name="Categoría"
    )
    image = models.URLField(blank=True, verbose_name="URL de imagen")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Última actualización")
    is_active = models.BooleanField(default=True, verbose_name="¿Activo?")
    
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['-created_at']

    def __str__(self):
        return self.name
