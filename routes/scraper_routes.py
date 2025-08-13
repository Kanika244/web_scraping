from flask import Blueprint, render_template, request, jsonify
from scraper import scrape_and_store_data
from models import get_scraped_data_collection

scraper_bp = Blueprint("scraper", __name__)

@scraper_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url")
        num_pages = int(request.form.get("num_pages"))

        # Scrape and store data in MongoDB
        scrape_and_store_data(url, num_pages)

        # Retrieve results from database
        collection = get_scraped_data_collection()
        results = list(collection.find({}, {"_id": 0}))  # Exclude _id

        return render_template("results.html", results=results)

    return render_template("index.html")
