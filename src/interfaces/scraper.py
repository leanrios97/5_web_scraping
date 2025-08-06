from abc import ABC, abstractmethod
from typing import List
from src.domain.entities.product_entity import ProductEntity

class Scraper(ABC): 
    @abstractmethod
    def scrape(self) -> List[ProductEntity]: 
        pass
    