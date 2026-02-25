from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Portfolio(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Position(models.Model):
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE)
    ticker = models.CharField(max_length=20)
    quantity = models.DecimalField(max_digits=15, decimal_places=4)
    avg_price = models.DecimalField(max_digits=15, decimal_places=4)
    purchase_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.ticker} ({self.quantity})"
    
class Transaction(models.Model):

    TYPE_CHOICES = (
        ("BUY", "Покупка"),
        ("SELL", "Продажа"),
    )

    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE)
    ticker = models.CharField(max_length=20)
    transaction_type = models.CharField(max_length=4, choices=TYPE_CHOICES)
    quantity = models.DecimalField(max_digits=15, decimal_places=4)
    price = models.DecimalField(max_digits=15, decimal_places=4)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def total_amount(self):
        return float(self.quantity) * float(self.price)

    def __str__(self):
        return f"{self.transaction_type} | {self.ticker} | {self.quantity}"