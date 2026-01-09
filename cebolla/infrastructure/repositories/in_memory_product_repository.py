# cebolla/infrastructure/repositories/in_memory_product_repository.py
from typing import Union, List
from domain.models import Product
from domain.repositories import IProductRepository

# Simulación de la base de datos en memoria
_products_db = {
    "PRD001": {"name": "Teclado Mecánico", "price": 120.50},
    "PRD002": {"name": "Mouse Gamer", "price": 45.00},
    "PRD003": {"name": "Monitor 24 pulgadas", "price": 250.75},
    "PRD004": {"name": "Auriculares con Micrófono", "price": 78.25},
}

class InMemoryProductRepository(IProductRepository):
    """
    Implementación concreta del repositorio de productos que usa un diccionario en memoria.
    Esta capa conoce los detalles de cómo se almacenan y recuperan los datos.
    """
    def get_product_by_id(self, product_id: str) -> Union[Product, None]:
        print(f"    (Infra/Repo: Buscando producto '{product_id}' en DB en memoria...)")
        product_data = _products_db.get(product_id)
        if product_data:
            return Product(id=product_id, **product_data)
        return None

    def get_all_products(self) -> List[Product]:
        print("    (Infra/Repo: Obteniendo todos los productos de DB en memoria...)")
        return [Product(id=pid, **pdata) for pid, pdata in _products_db.items()]
