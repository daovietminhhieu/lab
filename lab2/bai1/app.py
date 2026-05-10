from flask import Flask, render_template
from flask_cors import CORS
from routes import news_bp

app = Flask(__name__)
CORS(app) # Cho phép tất cả các origin truy cập API
app.register_blueprint(news_bp, url_prefix="/api/news")

@app.route("/")
def home():
    return render_template("dashboard.html")

if __name__ == "__main__":
    app.run(debug=True)