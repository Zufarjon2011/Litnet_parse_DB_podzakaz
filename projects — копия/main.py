import requests
from bs4 import BeautifulSoup as BS

CATEGORY = input("Enter book name: ")
URL = "https://litnet.com/ru/search?q="
FINAL_category = URL + CATEGORY
HEADER = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36"
}

html = requests.get(FINAL_category, headers=HEADER).text
soup = BS(html, "html.parser")
block = soup.find_all("div", class_="row book-item")

for inner in block:
    name = inner.find("span", itemprop="name").get_text(strip=True)
    link = inner.find("a")["href"]
    #inner scrape
    final_link = f"https://litnet.com{link}"
    html_inner = requests.get(final_link).text
    soup2 = BS(html_inner, "html.parser")
    block2 = soup2.find_all("div", class_="content-wrapper")

    for inner_inf in block2:
        author = inner_inf.find("span", itemprop="name").get_text(strip=True)
        price_tag = inner_inf.find("span", class_="ln_btn-get-text")
        if price_tag:
            price = price_tag.get_text(strip=True)
        else:
            price = "free / No price"
            image_link = inner_inf.find("img").get("src")
            # final text here

            print(f"Book name: {name}, book author: {author}, price: {price}, book link: {final_link}, book image: {image_link}")
