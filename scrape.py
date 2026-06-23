import csv
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

URL = "https://www.naukri.com/python-developer-jobs-in-bangalore"

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/114.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(options=options)

try:
    driver.get(URL)
    time.sleep(5)  # wait for JS to render job cards
    html = driver.page_source
finally:
    driver.quit()

soup = BeautifulSoup(html, "html.parser")
job_cards = soup.select(".srp-jobtuple-wrapper")

rows = []
for card in job_cards:
    title_elem = card.select_one("a.title")
    if not title_elem or not title_elem.get_text(strip=True):
        continue
    title = title_elem.get_text(strip=True)
    company_elem = card.select_one("a.comp-name")
    company = company_elem.get_text(strip=True) if company_elem else ""
    location_elem = card.select_one(".locWdth")
    location = location_elem.get_text(strip=True) if location_elem else ""
    link = title_elem.get("href", "")
    rows.append({
        "title": title,
        "company": company,
        "location": location,
        "link": link,
    })

with open("jobs.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "company", "location", "link"])
    writer.writeheader()
    writer.writerows(rows)

print(len(rows))