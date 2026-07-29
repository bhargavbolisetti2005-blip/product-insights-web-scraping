import requests
from bs4 import BeautifulSoup
import csv

class Scraper:

    def __init__(self):

        self.products = []
        self.base_url = "https://books.toscrape.com/catalogue/page-{}.html"

    def fetch_page(self, url):
        response = requests.get(url,headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        return response.text
    
    def scrape(self): 
        page = 1
        while len(self.products) < 300:
            url = self.base_url.format(page)
            print(f"\nScraping Page {page}")
            html = self.fetch_page(url)
            self.parse_page(html, page)
            page += 1

        print("\nScraping Completed!")
        print(f"Total Products : {len(self.products)}")

        self.save_csv()

    def parse_page(self, html, page):
        soup = BeautifulSoup(html, "html.parser")
        books = soup.find_all("article", class_="product_pod")
        for book in books:
            #print(product.prettify())
            product_name = book.h3.a["title"]
            product_url = "https://books.toscrape.com/catalogue/" + book.h3.a["href"]
            product_id = product_url.split("/")[-2]

            detail_html = self.fetch_page(product_url)
            detail_soup = BeautifulSoup(detail_html, "html.parser")
            category = detail_soup.find("ul", class_="breadcrumb").find_all("li")[2].get_text(strip=True)

            price = book.find("p", class_="price_color").get_text(strip=True)
            rating = book.find("p", class_="star-rating")["class"][1]
            availability = (book.find("p", class_="instock availability").get_text(strip=True))

            product_data = {
                "Product ID": product_id,
                "Product Name": product_name,
                "Category": category,
                "Price": price,
                "Discount": "N/A",
                "Rating": rating,
                "Number of Reviews": "N/A",
                "Availability": availability,
                "Product URL": product_url
            }
            self.products.append(product_data)
        print(f"Page {page} Completed | Total Products : {len(self.products)}")
    
    def save_csv(self):
        with open("raw_products.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file,fieldnames=["Product ID","Product Name","Category","Price","Discount",
                                                     "Rating","Number of Reviews","Availability","Product URL"]
                                    )
            writer.writeheader()
            writer.writerows(self.products)

        print("\nCSV File Saved Successfully!")

if __name__ == "__main__":
    scraper = Scraper()
    scraper.scrape()

