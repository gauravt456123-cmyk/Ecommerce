from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    
class Product(models.Model):

    CATEGORY_CHOICES = [
        ('gold', 'Gold'),
        ('silver', 'Silver'),
    ]

    KARAT_CHOICES = [
        ('24K', '24 Karat'),
        ('22K', '22 Karat'),
        ('18K', '18 Karat'),
    ]

    PURPOSE_CHOICES = [
        ('daily', 'Daily Wear'),
        ('wedding', 'Wedding'),
        ('festival', 'Festival'),
        ('gift', 'Gift'),
    ]

    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    stock = models.IntegerField(default=0)
    is_available = models.BooleanField(default=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    sold_quantity = models.IntegerField(default=0)

    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)

    weight = models.DecimalField(max_digits=10, decimal_places=2, help_text="Weight in grams")
    purity = models.CharField(max_length=50)  # Example: 99.9%, 92.5%

    karat = models.CharField(max_length=5, choices=KARAT_CHOICES)
    purpose = models.CharField(max_length=20, choices=PURPOSE_CHOICES)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return f"{self.product.name} Image"