from flask import Flask, jsonify
from flask_cors import CORS
import requests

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


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)