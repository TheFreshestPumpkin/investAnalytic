from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from analyst_app.models import Instrument, Portfolio, Position
from analyst_app.services.market_data import fetch_top_companies
from analyst_app.services.market_data import get_current_price


@login_required
def top_companies_page(request):

    # Загружаем/обновляем данные
    instruments = fetch_top_companies()

    return render(request, "top_companies.html", {
        "instruments": instruments
    })





@login_required
def add_to_portfolio(request, ticker):

    portfolio = Portfolio.objects.filter(owner=request.user).first()

    if not portfolio:
        return redirect("portfolio_page")

    quantity = float(request.GET.get("quantity", 1))
    current_price = get_current_price(ticker)

    # Проверяем, есть ли уже такая позиция
    position = Position.objects.filter(
        portfolio=portfolio,
        ticker=ticker
    ).first()

    if position:
        # Пересчитываем среднюю цену
        total_quantity = float(position.quantity) + quantity

        new_avg_price = (
            (float(position.quantity) * float(position.avg_price))
            + (quantity * current_price)
        ) / total_quantity

        position.quantity = total_quantity
        position.avg_price = new_avg_price
        position.save()

    else:
        Position.objects.create(
            portfolio=portfolio,
            ticker=ticker,
            quantity=quantity,
            avg_price=current_price
        )

    return redirect("portfolio_page")