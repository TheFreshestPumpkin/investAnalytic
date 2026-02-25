from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from analyst_app.models import Portfolio
from analyst_app.services.analytics import calculate_portfolio_metrics


@login_required
def metrics_page(request):
    portfolio = Portfolio.objects.filter(owner=request.user).first()

    if not portfolio:
        return render(request, "metrics.html", {"error": "Нет портфеля"})

    metrics = calculate_portfolio_metrics(portfolio)

    return render(request, "metrics.html", {"metrics": metrics})