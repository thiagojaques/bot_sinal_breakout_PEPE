import ccxt
import pandas as pd

exchange = ccxt.binance({
    "enableRateLimit": True
})

def download_data(symbol, timeframe, limit):

    ohlcv = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)

    df = pd.DataFrame(
        ohlcv,
        columns=["timestamp", "open", "high", "low", "close", "volume"]
    )

    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")

    return df
