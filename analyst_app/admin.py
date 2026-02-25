from django.contrib import admin
from .models import Portfolio, Position, MarketQuote

admin.site.register(Portfolio)
admin.site.register(Position)
admin.site.register(MarketQuote)