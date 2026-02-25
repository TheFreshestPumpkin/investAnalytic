from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from analyst_app.models import Portfolio, Transaction


@login_required
def transaction_history(request):

    portfolio = Portfolio.objects.filter(owner=request.user).first()

    transactions = []

    if portfolio:
        transactions = Transaction.objects.filter(
            portfolio=portfolio
        ).order_by("-date")

    return render(request, "transactions.html", {
        "transactions": transactions
    })