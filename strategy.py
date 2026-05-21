import pandas as pd

def apply_strategy(df):

    df["ema_fast"] = df["close"].ewm(span=9).mean()
    df["ema_slow"] = df["close"].ewm(span=21).mean()

    df["signal"] = None

    for i in range(1, len(df)):

        if df["ema_fast"].iloc[i] > df["ema_slow"].iloc[i] and df["ema_fast"].iloc[i-1] <= df["ema_slow"].iloc[i-1]:
            df.at[i, "signal"] = "BUY"

        elif df["ema_fast"].iloc[i] < df["ema_slow"].iloc[i] and df["ema_fast"].iloc[i-1] >= df["ema_slow"].iloc[i-1]:
            df.at[i, "signal"] = "SELL"

    return df
