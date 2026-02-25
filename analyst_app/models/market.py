from django.db import models

class MarketQuote(models.Model):
    ticker = models.CharField(max_length=20)
    date = models.DateField()
    close_price = models.DecimalField(max_digits=15, decimal_places=4)

    class Meta:
        unique_together = ("ticker", "date")
        ordering = ["date"]

    def __str__(self):
        return f"{self.ticker} - {self.date}"
    
class Instrument(models.Model):
    ticker = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    market_cap = models.BigIntegerField(null=True)

    def __str__(self):
        return f"{self.name} ({self.ticker})"