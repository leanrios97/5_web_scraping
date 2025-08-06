from src.domain.repositories.product_repository import ProductRepository
from src.domain.entities.product_entity import ProductEntity
from src.infrastructure.database.models.product_model import ProductModel

from typing import List
from sqlalchemy.orm import Session

class SQLProductRepository(ProductRepository): 
    def __init__(self, session_factory):
        self._session_factory = session_factory
    
    def save_products(self, db: Session, products: List[ProductEntity]) -> None:
        # db debe ser provisto por la capa superior
        objs = [
            ProductModel(name=p.name, price=p.price, category=p.category)
            for p in products
        ]
        db.add_all(objs)

    def get_all_product(self, db: Session) -> List[ProductEntity]:
        rows = db.query(ProductModel).all()
        return [
            ProductEntity(name=r.name, price=r.price, category=r.category)
            for r in rows
        ]