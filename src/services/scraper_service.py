from typing import List
from src.domain.entities.product_entity import ProductEntity
from src.interfaces.scraper import Scraper
from src.infrastructure.repositories.sql_product_repository import SQLProductRepository
from src.infrastructure.database.db import get_sessionmaker

class ScraperService:
    def __init__(self, scraper: Scraper, repository: SQLProductRepository, session_factory=None):
        self.scraper = scraper
        self.repository = repository
        # permitir inyectar session_factory (útil para tests). Si no se pasa, obtenemos la real.
        self.session_factory = session_factory or get_sessionmaker()

    def run(self) -> List[ProductEntity]:
        products = self.scraper.scrape()

        # control de transacción centralizado
        Session = self.session_factory
        with Session() as db:
            try:
                with db.begin():  # commit/rollback automático
                    self.repository.save_products(db, products)
            except:
                # opcional: loggear, convertir excepciones, etc.
                raise

        return products