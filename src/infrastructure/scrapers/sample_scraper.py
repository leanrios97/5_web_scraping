from typing import List
from bs4 import BeautifulSoup
import requests
import re
import json
from src.domain.entities.product_entity import ProductEntity
from src.interfaces.scraper import Scraper
from config.settings import get_setting


class SampleScraper(Scraper):
    settings = get_setting()

    def scrape(self) -> List[ProductEntity]:
        response = requests.get(self.settings.scraper_url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        products = []

        for item in soup.find_all("div", class_="item"): 
            a = item.find("a",  class_="product-box-overlay")
            onclick_value = a.get("onclick")

            match = re.search(r"enhancedClick\((\{.*\})\)", onclick_value)
            if match:
                data_str = match.group(1)  
                data = json.loads(data_str)  
                name = data['name']
                price = int(data['price']  )   
                category = data['category']       
                products.append(ProductEntity(name=name, price=price, category=category))

        return products

if __name__ == '__main__':
    sampleScreaper = SampleScraper()
    result = sampleScreaper.scrape()
    print(result)