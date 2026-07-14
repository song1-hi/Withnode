from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='product_image/', blank=True, null=True)
    purchase_url = models.URLField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name