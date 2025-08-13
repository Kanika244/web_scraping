import requests
from bs4 import BeautifulSoup
from models import get_scraped_data_collection

def scrape_and_store_data(base_url, num_pages):
    collection = get_scraped_data_collection()

    collection.delete_many({})

    for page in range(1, num_pages + 1):
        url = f"{base_url}?page={page}" if '?' not in base_url else f"{base_url}&page={page}"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")

            # Extract headings & links
            headings = [tag.text.strip() for tag in soup.find_all(["h1", "h2", "h3"])]
            links = [a["href"] for a in soup.find_all("a", href=True)]

            # Store in MongoDB
            collection.insert_one({
                "url": url,
                "page_number": page,
                "headings": headings,
                "links": links,
            })

        except requests.RequestException as e:
            print(f"Error scraping {url}: {e}")
