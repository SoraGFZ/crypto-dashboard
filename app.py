import requests
from flask import Flask, render_template, request

app = Flask(__name__)


def get_crypto_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 20,
        "page": 1,
        "sparkline": False
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    return response.json()

@app.route("/", methods=["GET"])
def index():
    query = request.args.get("q", "").lower()

    try:
        coins = get_crypto_data()
    except requests.RequestException:
        coins = []

    if query:
        coins = [
            coin for coin in coins
            if query in coin["name"].lower() or query in coin["symbol"].lower()
        ]

    return render_template("index.html", coins=coins, query=query)


if __name__ == "__main__":
    app.run(debug=True)