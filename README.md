# Web Scraper Project

## Descripción

Este proyecto realiza scraping de productos específicamente adaptado para el sitio web `https://www.venex.com.ar/notebooks`, extrayendo información de libros como título, precio y categoría. Los datos se almacenan en una base de datos PostgreSQL y se generan visualizaciones de los mismos. Está diseñado siguiendo principios de arquitectura limpia, patrones de diseño y principios SOLID para garantizar un código modular, mantenible y escalable. Incluye un patrón Factory que permite extender el sistema para scrapear múltiples sitios web en el futuro.

## Teoría

### Arquitectura

El proyecto utiliza una **arquitectura por capas** para separar responsabilidades y facilitar la extensibilidad:

- **Capa de Dominio**: Define los modelos de datos (`ProductEntity`) que representan la lógica del negocio.
- **Capa de Interfaces**: Contiene interfaces abstractas (`Scraper`) que definen contratos para los scrapers.
- **Capa de Servicios**: Orquesta la lógica de negocio (`ScraperService`), coordinando el scraping y el almacenamiento.
- **Capa de Infraestructura**: Incluye implementaciones concretas, como el acceso a la base de datos (`ProductRepository`) y los scrapers (`SampleScraper`).
- **Capa de Visualización**: Genera gráficos (`Visualizer`) a partir de los datos procesados.

Esta separación asegura que los cambios en una capa (por ejemplo, agregar un nuevo scraper) no afecten a las demás.

### Patrones de diseño

- **Repository Pattern**: `ProductRepository` abstrae las operaciones de la base de datos, permitiendo cambiar el sistema de almacenamiento sin modificar la lógica de negocio.
- **Factory Pattern**: `ScraperFactory` permite instanciar diferentes scrapers según el sitio web, facilitando la extensibilidad. Como futura mejora, se pueden agregar nuevos scrapers para otros sitios web, permitiendo recopilar datos de múltiples fuentes sin modificar el núcleo del sistema.
- **Dependency Injection**: Las dependencias (como el scraper o el repositorio) se inyectan en `ScraperService`, reduciendo el acoplamiento.

### Principios SOLID

- **S (Single Responsibility)**: Cada clase tiene una sola responsabilidad (por ejemplo, `SampleScraper` solo scrapea, `Visualizer` solo genera gráficos).
- **O (Open/Closed)**: El sistema está abierto a extensión (nuevos scrapers) pero cerrado a modificaciones (no se altera el núcleo).
- **L (Liskov Substitution)**: Los scrapers implementan la interfaz `Scraper`, asegurando que cualquier scraper pueda usarse sin romper el sistema.
- **I (Interface Segregation)**: La interfaz `Scraper` es pequeña y específica, evitando métodos innecesarios.
- **D (Dependency Inversion)**: Las clases dependen de abstracciones (como `Scraper` o `ProductRepository`) en lugar de implementaciones concretas.

### Diagrama de Arquitectura

```mermaid
web_scraper_project/
├── config/
│   ├── config.py                               # Get db url
│   └── settings.py                             # Configuraciones (URL, credenciales DB)
├── src/
│   ├── domain/                                 # Modelos de dominio
│   │   ├── entities/
│   │   │   └── product_entity.py               # Modelo de datos para productos
│   │   └── repositories/
│   │       └── product_repository.py           # Repositorio de abstracción.       
│   ├── interfaces/                             # Interfaces abstractas
│   │   └── scraper.py                          # Interfaz para scrapers
│   ├── services/                               # Lógica de negocio
│   │   └── scraper_service.py                  # Servicio que coordina el scraping
│   ├── infrastructure/                         # Implementaciones concretas
│   │   ├── database/                           # Conexión y operaciones con DB
│   │   │   ├── models                          # Campos de la db con el orm
│   │   │   │   └── product_model.py            # Datos de la tabla
|   |   |   └── db.py                           # Singleton session db  
│   │   ├── repositories                        # Repositorio para PostgreSQL
│   │   │       └── sql_product_repository.py   # Operaciones db 
│   │   └── scrapers/                           # Implementaciones de scrapers
│   │       └── sample_scraper.py               # Scraper para un sitio web de ejemplo
│   └── visualization/                          # Generación de gráficos
│       └── visualizer.py                       # Lógica para generar gráficos
├── main.py                                     # Punto de entrada
├── requirements.txt                            # Dependencias
├── .env                                        # <------ Agregarlo con tus datos
└── README.md
```

## Requisitos

- Python 3.8+
- PostgreSQL
- Dependencias: ver `requirements.txt`

## Instalación

1. Clona el repositorio.
2. Instala las dependencias: `pip install -r requirements.txt`
3. Configura las variables de entorno para la base de datos (DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD).
4. Asegúrate de que PostgreSQL esté ejecutándose.

## Ejecución

1. Ejecuta el script principal: `python main.py`
2. El programa scrapeará los datos de `https://www.venex.com.ar/notebooks`, los almacenará en la base de datos y generará un gráfico (`price_by_category.png`).

## Estructura

- `config/`: Configuraciones (URL, credenciales de la base de datos).
- `src/domain/`: Modelos de datos (`Product`).
- `src/interfaces/`: Interfaces abstractas (`Scraper`).
- `src/services/`: Lógica de negocio (`ScraperService`).
- `src/infrastructure/`: Implementaciones:
  - `database/`: Operaciones con la base de datos (`ProductRepository`).
  - `scrapers/`: Implementaciones de scrapers (`SampleScraper`, `ScraperFactory`).
- `src/visualization/`: Generación de gráficos (`Visualizer`).
- `main.py`: Punto de entrada.
- `requirements.txt`: Dependencias.
- `README.md`: Documentación.

## Notas

- El scraper está adaptado específicamente para `https://www.venex.com.ar/notebooks`. Para usar otro sitio, crea una nueva clase en `src/infrastructure/scrapers/` que implemente la interfaz `Scraper` y actualiza `ScraperFactory` para incluir el nuevo sitio.
- Como futura mejora, el patrón Factory permite agregar soporte para múltiples sitios web, recopilando datos de varias fuentes sin modificar el núcleo del sistema.
- Experimenta con `Visualizer` para generar diferentes tipos de gráficos (por ejemplo, histogramas o gráficos de dispersión).