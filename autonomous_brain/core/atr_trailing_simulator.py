import numpy as np
import pandas as pd
import yfinance as yf


def compute_atr(df: pd.DataFrame, period: int = 14) -> pd.Series:
    """Wilder yöntemiyle True Range ve ATR serisi hesaplar."""
    high = df["High"]
    low = df["Low"]
    prev_close = df["Close"].shift(1)

    tr = pd.concat(
        [
            high - low,
            (high - prev_close).abs(),
            (low - prev_close).abs(),
        ],
        axis=1,
    ).max(axis=1)

    # Wilder düzeltmesi (ewm alpha=1/period)
    return tr.ewm(alpha=1 / period, adjust=False).mean()


def simulate_atr_trailing_stop(
    ticker: str = "THYAO.IS",
    start: str = "2024-06-01",
    end: str | None = None,
    atr_period: int = 14,
    atr_multiplier: float = 2.5,
    initial_capital: float = 100_000.0,
) -> tuple[pd.DataFrame, dict]:
    """Basit tek pozisyonlu ATR iz süren stop simülasyonu çalıştırır."""
    raw = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if raw.empty:
        raise ValueError(f"{ticker} için veri alınamadı.")

    if isinstance(raw.columns, pd.MultiIndex):
        raw.columns = raw.columns.get_level_values(0)

    df = raw[["Open", "High", "Low", "Close", "Volume"]].dropna().copy()
    df["ATR"] = compute_atr(df, period=atr_period)
    df["Stop_Pct_Est"] = (df["ATR"] * atr_multiplier / df["Close"]) * 100.0

    in_position = False
    entry_price = 0.0
    shares = 0
    highest_high = 0.0
    active_stop = np.nan

    records = []

    for date, row in df.iterrows():
        close_p = float(row["Close"])
        high_p = float(row["High"])
        low_p = float(row["Low"])
        atr_val = float(row["ATR"])

        action = "HOLD"
        realized_pnl = 0.0

        # İlk geçerli işlem gününde giriş (örnek amaçlı basit başlangıç)
        if not in_position and not np.isnan(atr_val) and atr_val > 0 and len(records) == atr_period:
            shares = int(initial_capital // close_p)
            if shares > 0:
                in_position = True
                entry_price = close_p
                highest_high = high_p
                active_stop = highest_high - (atr_multiplier * atr_val)
                action = "BUY"

        elif in_position:
            # Fiyat yükseldiyse yeni tepe ve yeni stop seviyesi
            if high_p > highest_high:
                highest_high = high_p

            candidate_stop = highest_high - (atr_multiplier * atr_val)
            # İz süren stop asla aşağı çekilmez
            if not np.isnan(candidate_stop):
                active_stop = candidate_stop if np.isnan(active_stop) else max(active_stop, candidate_stop)

            # Gün içi en düşük fiyat stop seviyesine temas ettiyse çıkış
            if not np.isnan(active_stop) and low_p <= active_stop:
                exit_price = min(close_p, active_stop)
                realized_pnl = (exit_price - entry_price) * shares
                in_position = False
                action = "TRAILING_STOP_EXIT"

        equity = (
            initial_capital + realized_pnl
            if not in_position
            else (initial_capital - shares * entry_price) + (shares * close_p)
        )

        records.append(
            {
                "Date": date,
                "Close": round(close_p, 2),
                "ATR_14": round(atr_val, 2) if not np.isnan(atr_val) else np.nan,
                "Stop_Pct_Est": round(float(row["Stop_Pct_Est"]), 2) if not np.isnan(row["Stop_Pct_Est"]) else np.nan,
                "Active_Stop": round(float(active_stop), 2) if in_position and not np.isnan(active_stop) else np.nan,
                "Action": action,
                "Equity": round(float(equity), 2),
            }
        )

    sim_df = pd.DataFrame(records).set_index("Date")
    final_equity = float(sim_df["Equity"].iloc[-1])
    total_return_pct = ((final_equity - initial_capital) / initial_capital) * 100.0

    summary = {
        "ticker": ticker,
        "multiplier": atr_multiplier,
        "initial_capital": initial_capital,
        "final_equity": round(final_equity, 2),
        "total_return_pct": round(total_return_pct, 2),
        "exits": int((sim_df["Action"] == "TRAILING_STOP_EXIT").sum()),
    }
    return sim_df, summary


if __name__ == "__main__":
    sim_df, summary = simulate_atr_trailing_stop(
        ticker="THYAO.IS",
        start="2024-06-01",
        end=None,
        atr_period=14,
        atr_multiplier=2.5,
        initial_capital=100_000.0,
    )
    print("Özet:", summary)
    actions = sim_df[sim_df["Action"] != "HOLD"]
    print(actions.tail(10))
