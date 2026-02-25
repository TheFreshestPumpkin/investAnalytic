from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from datetime import datetime
from analyst_app.services.market_data import fetch_weekly_quotes
from analyst_app.models import (
    Portfolio,
    Position,
    MarketQuote,
    Instrument,
    Transaction
)

from analyst_app.services.analytics import calculate_portfolio_metrics


# -----------------------------
# ДОБАВЛЕНИЕ ПОЗИЦИИ ВРУЧНУЮ
# -----------------------------
@login_required
def add_manual_position(request):

    portfolio = Portfolio.objects.filter(owner=request.user).first()

    if not portfolio:
        return redirect("portfolio_page")

    if request.method == "POST":

        ticker = request.POST.get("ticker")
        quantity = float(request.POST.get("quantity"))
        price = float(request.POST.get("price"))
        date_value = request.POST.get("date")

        purchase_date = datetime.strptime(date_value, "%Y-%m-%d").date()

        position = Position.objects.filter(
            portfolio=portfolio,
            ticker=ticker
        ).first()

        if position:
            # Пересчёт средней цены
            total_quantity = float(position.quantity) + quantity

            new_avg_price = (
                (float(position.quantity) * float(position.avg_price))
                + (quantity * price)
            ) / total_quantity

            position.quantity = total_quantity
            position.avg_price = new_avg_price
            position.purchase_date = purchase_date
            position.save()

        else:
            Position.objects.create(
                portfolio=portfolio,
                ticker=ticker,
                quantity=quantity,
                avg_price=price,
                purchase_date=purchase_date
            )

        # Сохраняем транзакцию
        Transaction.objects.create(
            portfolio=portfolio,
            ticker=ticker,
            transaction_type="BUY",
            quantity=quantity,
            price=price,
            date=purchase_date
        )

    return redirect("portfolio_page")


# -----------------------------
# СТРАНИЦА ПОРТФЕЛЯ
# -----------------------------
@login_required
def portfolio_page(request):

    portfolio = Portfolio.objects.filter(owner=request.user).first()

    positions = []
    total_value = 0
    metrics = None

    if portfolio:
        positions = Position.objects.filter(portfolio=portfolio)

        for p in positions:

            quote = MarketQuote.objects.filter(
                ticker=p.ticker
            ).order_by("-date").first()

            if quote:
                current_price = float(quote.close_price)

                p.current_price = current_price
                p.profit = (
                    (current_price - float(p.avg_price))
                    * float(p.quantity)
                )

                total_value += float(p.quantity) * current_price

            else:
                p.current_price = 0
                p.profit = 0
        for p in positions:
            fetch_weekly_quotes(p.ticker)
        # Аналитика портфеля
        metrics = calculate_portfolio_metrics(portfolio)

    instruments = Instrument.objects.all()

    return render(request, "portfolio.html", {
        "portfolio": portfolio,
        "positions": positions,
        "total_value": round(total_value, 2),
        "metrics": metrics,
        "instruments": instruments
    })

@login_required
def sell_position(request):

    portfolio = Portfolio.objects.filter(owner=request.user).first()

    if not portfolio:
        return redirect("portfolio_page")

    if request.method == "POST":

        ticker = request.POST.get("ticker")
        quantity = float(request.POST.get("quantity"))
        price = float(request.POST.get("price"))
        date_value = request.POST.get("date")

        sell_date = datetime.strptime(date_value, "%Y-%m-%d").date()

        position = Position.objects.filter(
            portfolio=portfolio,
            ticker=ticker
        ).first()

        if not position:
            return redirect("portfolio_page")

        if quantity > float(position.quantity):
            return redirect("portfolio_page")  # нельзя продать больше чем есть

        # уменьшаем позицию
        remaining_quantity = float(position.quantity) - quantity

        if remaining_quantity == 0:
            position.delete()
        else:
            position.quantity = remaining_quantity
            position.save()

        # записываем транзакцию
        Transaction.objects.create(
            portfolio=portfolio,
            ticker=ticker,
            transaction_type="SELL",
            quantity=quantity,
            price=price,
            date=sell_date
        )

    return redirect("portfolio_page")