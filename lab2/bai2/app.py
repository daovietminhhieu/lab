from flask import Flask, jsonify, render_template, request
from scraper import get_lazada_products
from weather import get_weather
from news import get_news
from covid import get_covids
from exchange import get_exchange_rates
from github import get_github_repos

app = Flask(__name__)

@app.route("/api/lazada")
def api_lazada():
    return jsonify(get_lazada_products())

@app.route("/api/weather")
def api_weather():
    return jsonify(get_weather())

@app.route("/api/news")
def api_news():
    return jsonify(get_news())

@app.route("/api/covid")
def api_covid():
    country = request.args.get("country", "vietnam")
    return jsonify(get_covids(country))

@app.route("/api/exchange_rate")
def api_exchange_rate():
    return jsonify(get_exchange_rates())

@app.route("/api/github")
def api_github():
    return jsonify(get_github_repos())

@app.route("/")
def home():
    return render_template("dashboard.html")

if __name__ == "__main__":
    app.run(debug=True, port=5001)
