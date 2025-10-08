from flask import Flask, jsonify
from flask_cors import CORS
import requests
import concurrent.futures

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/api/altcoin-season', methods=['GET'])
def get_altcoin_season():
    try:
        api_key = ""  
        url = "https://open-api-v4.coinglass.com/api/index/altcoin-season"
        headers = {"CG-API-KEY": api_key}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("code") == "0":
            return jsonify(data["data"])
        else:
            return jsonify({"error": data.get("msg")}), 500
    except requests.RequestException as e:
        return jsonify({"error": f"Failed to fetch data: {str(e)}"}), 500

@app.route('/api/top-coins', methods=['GET'])
def get_top_coins():
    API_KEY = "" 
    headers = {"x-cg-pro-api-key": API_KEY}

    def get_top_100():
        url = "https://pro-api.coingecko.com/api/v3/coins/markets"
        params = {"vs_currency": "usd", "order": "market_cap_desc", "per_page": 100, "page": 1}
        res = requests.get(url, headers=headers, params=params)
        res.raise_for_status()
        return [coin["id"] for coin in res.json()]

    def fetch_coin_data(coin_id):
        url = f"https://pro-api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
        params = {"vs_currency": "usd", "days": 90}
        try:
            r = requests.get(url, headers=headers, params=params, timeout=10)
            if r.status_code != 200:
                return None
            data = r.json()
            prices = data.get("prices", [])
            if len(prices) < 2:
                return None
            start_price, end_price = prices[0][1], prices[-1][1]
            if start_price <= 0:
                return None
            change = ((end_price - start_price) / start_price) * 100
            return {
                "coin": coin_id,
                "start_price": round(start_price, 4),
                "end_price": round(end_price, 4),
                "change_%": round(change, 2)
            }
        except Exception:
            return None

    try:
        coin_ids = get_top_100()
        performance = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            results = executor.map(fetch_coin_data, coin_ids)
        for res in results:
            if res:
                performance.append(res)
        if not performance:
            return jsonify({"error": "No performance data found"}), 500
        top_30 = sorted(performance, key=lambda x: x["change_%"], reverse=True)[:30]
        return jsonify(top_30)
    except requests.RequestException as e:
        return jsonify({"error": f"Failed to fetch data: {str(e)}"}), 500

@app.route('/api/market-overview', methods=['GET'])
def get_market_overview():
    try:
        url = "https://api.coingecko.com/api/v3/global"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        overview = {
            "total_market_cap_usd": data["data"]["total_market_cap"].get("usd", 0),
            "btc_dominance": data["data"]["market_cap_percentage"].get("btc", 0),
            "total_volume_usd": data["data"]["total_volume"].get("usd", 0),
            "avg_price_change_24h": round(data["data"].get("market_cap_change_percentage_24h_usd", 0), 2)
        }
        return jsonify(overview)
    except requests.RequestException as e:
        return jsonify({"error": f"Failed to fetch market overview: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)