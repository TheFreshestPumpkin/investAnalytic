import numpy as np
from analyst_app.models import Position, MarketQuote


import numpy as np
from analyst_app.models import Position, MarketQuote


def calculate_portfolio_metrics(portfolio):

    positions = Position.objects.filter(portfolio=portfolio)

    if not positions.exists():
        return None

    # Получаем все уникальные даты
    all_dates = (
        MarketQuote.objects
        .values_list("date", flat=True)
        .distinct()
        .order_by("date")
    )

    portfolio_values = []

    for current_date in all_dates:

        daily_value = 0

        for position in positions:

            quote = MarketQuote.objects.filter(
                ticker=position.ticker,
                date=current_date
            ).first()

            if quote:
                daily_value += float(position.quantity) * float(quote.close_price)

        if daily_value > 0:
            portfolio_values.append(daily_value)

    if len(portfolio_values) < 2:
        return {
            "total_return": 0,
            "volatility": 0,
            "max_drawdown": 0
        }

    portfolio_values = np.array(portfolio_values)

    returns = np.diff(portfolio_values) / portfolio_values[:-1]

    total_return = (portfolio_values[-1] / portfolio_values[0] - 1) * 100
    volatility = np.std(returns) * 100

    peak = np.maximum.accumulate(portfolio_values)
    drawdown = (portfolio_values - peak) / peak
    max_drawdown = np.min(drawdown) * 100

    return {
        "total_return": round(total_return, 2),
        "volatility": round(volatility, 2),
        "max_drawdown": round(max_drawdown, 2)
    }