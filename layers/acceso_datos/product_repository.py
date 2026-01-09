# acceso_datos/product_repository.py
#-------------------
# Capa de Acceso a Datos (Data Access Layer)
#-------------------
# Responsabilidad: Interactuar con la fuente de datos (en este caso, un diccionario simulado).
# No contiene ninguna lógica de negocio. Su única función es leer y escribir datos.

from typing import Union, List
from modelo.models import Product

_products_db = {
    "PRD001": {"name": "Teclado Mecánico", "price": 120.50},
    "PRD002": {"name": "Mouse Gamer", "price": 45.00},
    "PRD003": {"name": "Monitor 24 pulgadas", "price": 250.75},
    "PRD004": {"name": "Auriculares con Micrófono", "price": 78.25},
}

def get_product_by_id(product_id: str) -> Union[Product, None]:
    """
    Busca los detalles de un producto en la "base de datos" y devuelve un objeto Product.
    
    Args:
        product_id: El identificador único del producto.
        
    Returns:
        Un objeto Product o None si no se encuentra.
    """
    print(f"    (Acceso a Datos: Buscando producto '{product_id}'...)")
    product_data = _products_db.get(product_id)
    if product_data:
        # Crea y devuelve un objeto Product en lugar de un diccionario
        return Product(id=product_id, **product_data)
    return None

def get_all_products() -> List[Product]:
    """
    Devuelve una lista de todos los productos disponibles en la "base de datos".
    
    Returns:
        Una lista de objetos Product.
    """
    print("    (Acceso a Datos: Obteniendo todos los productos...)")
    return [Product(id=pid, **pdata) for pid, pdata in _products_db.items()]


