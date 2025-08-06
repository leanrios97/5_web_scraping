from src.services.scraper_service import ScraperService
from src.infrastructure.scrapers.sample_scraper import SampleScraper
from src.infrastructure.repositories.sql_product_repository import SQLProductRepository
from src.visualization.visualizer import Visualizer
from src.infrastructure.database.db import get_sessionmaker

def main():

    session_factory = get_sessionmaker()
    # Inicializar dependencias
    scraper = SampleScraper()
    repository = SQLProductRepository(session_factory)
    service = ScraperService(scraper, repository)
    
    # Ejecutar scraping y almacenamiento
    products = service.run()
    
    # Generar visualización
    visualizer = Visualizer(products)
    visualizer.plot_price_by_category()
    print("Scraping completado y gráfico generado: price_by_category.png")

if __name__ == "__main__":
    main()