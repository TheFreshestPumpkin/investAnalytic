import yfinance as yf
from datetime import date
from analyst_app.models import Instrument, MarketQuote
import yfinance as yf
from datetime import date, timedelta
from analyst_app.models import MarketQuote


def fetch_weekly_quotes(ticker_symbol):

    ticker = yf.Ticker(ticker_symbol)

    # Берём последние 7 дней
    data = ticker.history(period="7d")

    for index, row in data.iterrows():

        quote_date = index.date()
        close_price = float(row["Close"])

        MarketQuote.objects.update_or_create(
            ticker=ticker_symbol,
            date=quote_date,
            defaults={"close_price": close_price}
        )

def fetch_top_companies():
    TOP_TICKERS = [
        "AAPL", "MSFT", "GOOGL", "AMZN", "NVDA",
        "META", "TSLA", "BRK-B", "LLY", "AVGO"
    ]

    instruments = []

    for ticker_symbol in TOP_TICKERS:
        ticker = yf.Ticker(ticker_symbol)
        info = ticker.info

        current_price = info.get("regularMarketPrice", 0)

        instrument, _ = Instrument.objects.update_or_create(
            ticker=ticker_symbol,
            defaults={
                "name": info.get("shortName", ticker_symbol),
                "market_cap": info.get("marketCap", 0)
            }
        )

        # Сохраняем котировку
        MarketQuote.objects.update_or_create(
            ticker=ticker_symbol,
            date=date.today(),
            defaults={"close_price": current_price}
        )

        # ВАЖНО: добавляем цену в объект
        instrument.current_price = current_price

        instruments.append(instrument)

    return instruments

def get_current_price(ticker_symbol):
    ticker = yf.Ticker(ticker_symbol)
    info = ticker.info
    return info.get("regularMarketPrice", 0)