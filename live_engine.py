import time
import config
from data_loader import download_data
from strategy import apply_strategy
from telegram import send_telegram


def run():

    print("📂 Carregando histórico inicial...")

    df = download_data(config.SYMBOL, config.TIMEFRAME, config.CANDLE_LIMIT)

    print(f"✅ Histórico carregado: {len(df)} candles")

    last_timestamp = df["timestamp"].iloc[-1]

    while True:

        try:

            df = download_data(config.SYMBOL, config.TIMEFRAME, config.CANDLE_LIMIT)
            df = apply_strategy(df)

            candle = df.iloc[-2]

            if candle["timestamp"] != last_timestamp:

                last_timestamp = candle["timestamp"]

                print("\n📊 Novo candle fechado:", candle["timestamp"])

                signal = candle["signal"]

                if signal:

                    msg = f"""
                        🚨 TRADING SIGNAL STRATEGY PEPE

                        Ativo: {config.SYMBOL}
                        Sinal: {signal}
                        Preço: {candle["close"]}
                        Hora: {candle["timestamp"]}
                        """

                    print(msg)
                    send_telegram(msg)

            time.sleep(10)

        except Exception as e:

            print("🚨 BOT ERROR:", e)
            time.sleep(5)
