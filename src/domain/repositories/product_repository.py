from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.entities.product_entity import ProductEntity

class ProductRepository(ABC): 

    @abstractmethod
    def save_products(self, product: ProductEntity) -> ProductEntity: 
        pass 

    @abstractmethod
    def get_all_product(self) -> List[ProductEntity]: 
        pass
        