from django.db import models

class Branch(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)

    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)


class Order(models.Model):
    POPCORN_CHOICES = [
        ('classic', 'Classic (Small Bag)'),
        ('butter', 'Butter'),
        ('cheese', 'Cheese'),
        ('caramel', 'Caramel')
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('preparing', 'Preparing'),
        ('dispatched', 'Dispatched'),
        ('delivered', 'Delivered'),
    ]


    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='orders')
    customer_name = models.CharField(max_length=120)
    phone_number = models.CharField(max_length=30)
    shipping_address = models.TextField()
    popcorn_type = models.CharField(max_length=30, choices=POPCORN_CHOICES)
    quantity = models.PositiveIntegerField(default=1)
    price_total = models.DecimalField(max_digits=8, decimal_places=2)
    note = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} @ {self.branch.name} by {self.customer_name}"
