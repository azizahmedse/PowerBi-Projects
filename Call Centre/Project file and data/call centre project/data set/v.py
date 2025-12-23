from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import csv
import os
import time

# ---------- 1. Set up Selenium ---------- #
driver_path = r"C:\Users\Haseeb\Downloads\chromedriver-win64\chromedriver.exe"
service = ChromeService(driver_path)
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")   # Headless Chrome
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(service=service, options=options)

# ---------- 2. Scrape first page ---------- #
rows = []
base_url = "https://sandbox.oxylabs.io"
first_page_url = f"{base_url}/products?page=1"
print(f"🔎 Scraping first page: {first_page_url}")
driver.get(first_page_url)

try:
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.product-card"))
    )
except Exception as e:
    print("⛔️ No product cards found. Stopping.")
    driver.quit()
    exit()

# Get all product links from the first page
soup = BeautifulSoup(driver.page_source, "html.parser")
product_cards = soup.select("div.product-card")

product_links = []
for card in product_cards:
    link = card.select_one("a[href]")
    if link and link['href']:
        product_links.append(link['href'])

product_links = list(set(product_links))  # remove duplicates

# ---------- 3. Scrape each product page ---------- #
for link in product_links:
    product_url = f"{base_url}{link}" if not link.startswith("http") else link
    print(f"🔄 Scraping product: {product_url}")
    driver.get(product_url)
    
    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.product-info-wrapper"))
        )
    except Exception as e:
        print(f"⛔️ Failed to load product page: {product_url}")
        continue
    
    product_soup = BeautifulSoup(driver.page_source, "html.parser")
    
    # Extract data
    title = product_soup.select_one("h2.title").get_text(strip=True) if product_soup.select_one("h2.title") else "N/A"
    
    # Price
    price = product_soup.select_one("div.price").get_text(strip=True) if product_soup.select_one("div.price") else "N/A"
    
    # Rating (count number of star icons)
    rating = len(product_soup.select("svg.star-icon")) if product_soup.select("svg.star-icon") else 0
    
    # Availability
    availability = product_soup.select_one("p.availability").get_text(strip=True) if product_soup.select_one("p.availability") else "N/A"
    
    # Developer
    developer = "N/A"
    dev_span = product_soup.select_one("span.brand.developer")
    if dev_span:
        developer = dev_span.get_text().replace("Developer:", "").strip()
    
    # Platform
    platform = "N/A"
    platform_span = product_soup.select_one("span.game-platform")
    if platform_span:
        platform = platform_span.get_text(strip=True)
    
    # Type (might need adjustment based on actual HTML)
    product_type = "N/A"
    type_spans = product_soup.select("div.brand-wrapper span")
    for span in type_spans:
        if "Type:" in span.get_text():
            product_type = span.get_text().replace("Type:", "").strip()
            break
    
    # Description
    description = product_soup.select_one("p.description").get_text(strip=True) if product_soup.select_one("p.description") else "N/A"
    
    # Tags/Genres
    tags = []
    genre_spans = product_soup.select("span.genre")
    if genre_spans:
        tags = [genre.get_text(strip=True) for genre in genre_spans]
    
    rows.append([
        title, 
        price, 
        rating,
        availability,
        developer,
        platform,
        product_type,
        ", ".join(tags),
        description,
        product_url  # Adding URL for reference
    ])
    
    time.sleep(1)  # polite delay

driver.quit()

# ---------- 4. Save to CSV ---------- #
csv_file = "product_details.csv"
headers = [
    "Title", "Price", "Rating", "Availability", 
    "Developer", "Platform", "Type", "Tags", "Description", "URL"
]

with open(csv_file, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(rows)

print(f"✅ Scraped {len(rows)} products. Data saved to: {os.path.abspath(csv_file)}")