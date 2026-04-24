@app.get("/stock/{symbol}")
def get_stock(symbol: str):

    stock = yf.Ticker(symbol)
    df = stock.history(period="1mo")

    df = df.reset_index()

    latest_price = df["Close"].iloc[-1]
    previous_price = df["Close"].iloc[-2]

    change = latest_price - previous_price
    percent_change = (change / previous_price) * 100

    summary = {
        "dates": df["Date"].astype(str).tolist(),
        "prices": df["Close"].tolist(),
        "latest_price": round(latest_price, 2),
        "change": round(change, 2),
        "percent_change": round(percent_change, 2),
        "high": round(df["High"].max(), 2),
        "low": round(df["Low"].min(), 2),
        "volume": int(df["Volume"].iloc[-1])
    }

    return summary