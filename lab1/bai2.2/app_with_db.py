from flask import Flask, render_template
from db import getmysql_connection

app = Flask(__name__)

def get_products_from_db():
    conn = getmysql_connection()
    cursor = conn.cursor()
    sql = "SELECT * FROM lazada_products"
    cursor.execute(sql)
    rows=cursor.fetchall()
    conn.close()
    return rows

@app.route("/")
def home():
    products = get_products_from_db()
    return render_template("products_from_db.html", products=products)

if(__name__ == "__main__"):
    app.run(debug=True)