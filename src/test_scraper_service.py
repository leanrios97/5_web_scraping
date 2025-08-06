from src.domain.entities.product_entity import ProductEntity
from src.services.scraper_service import ScraperService

# Mock del scraper
class FakeScraper:
    def scrape(self):
        print("Scraping simulado...")
        return [
            ProductEntity(name="Producto 1", price=100.0, category="Categoria A"),
            ProductEntity(name="Producto 2", price=200.0, category="Categoria B"),
        ]

# Mock del repositorio
class FakeRepository:
    def save_products(self, db, products):
        print(f"Guardando {len(products)} productos en la base...")
        for p in products:
            print(f"- {p.name} | {p.price} | {p.category}")

# Mock de sesión (no se conecta a una DB real)
class FakeSession:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        pass
    def begin(self):
        return self
    def commit(self):
        print("Commit simulado")
    def rollback(self):
        print("Rollback simulado")

def fake_sessionmaker():
    # Devuelve un factory que crea sesiones falsas
    return lambda: FakeSession()

if __name__ == "__main__":
    scraper = FakeScraper()
    repo = FakeRepository()
    service = ScraperService(scraper, repo, session_factory=fake_sessionmaker())

    products = service.run()
    print("Productos devueltos:", products)
