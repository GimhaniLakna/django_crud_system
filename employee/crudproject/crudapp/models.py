from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name="name")
    description = models.TextField(verbose_name="description")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="price")
    quantity = models.IntegerField(verbose_name="quantity")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "The item"
        verbose_name_plural = "goods"