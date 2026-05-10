from flask import Blueprint, jsonify

from vnexpress_crawler import crawl_vnexpress
from thanhnien_crawler import crawl_thanhnien

news_bp = Blueprint("news", __name__)

@news_bp.route("/vnexpress")
def api_vnexpress():
    articles = crawl_vnexpress();
    return jsonify(articles)

@news_bp.route("/thanhnien")
def api_thanhhnien():
    articles = crawl_thanhnien();
    return jsonify(articles)
