# /servicios/product_service.py
#-------------------
# Capa de Servicio de Productos (Product Service Layer)
#-------------------
# Responsabilidad: Servir como intermediario para la lógica de negocio de productos.
# En este caso, su rol es simple: obtener los datos desde la capa de repositorio
# y pasarlos a la capa de presentación. Asegura que la presentación no acceda
# directamente al repositorio.

from typing import List, Union
from modelo.models import Product
# Importa desde el repositorio, no desde el antiguo 'data_access'
from acceso_datos import product_repository

def get_available_products() -> List[Product]:
    """
    Pide al repositorio de productos todos los productos disponibles.
    
    Returns:
        Una lista de objetos Product.
    """
    print("  (Servicio de Productos: Solicitando lista de productos...)")
    return product_repository.get_all_products()

def find_product_by_id(product_id: str) -> Union[Product, None]:
    """
    Pide al repositorio de productos que busque un producto por su ID.
    
    Args:
        product_id: El ID del producto a buscar.
        
    Returns:
        Un objeto Product o None si no se encuentra.
    """
    print(f"  (Servicio de Productos: Solicitando producto '{product_id}'...)")
    return product_repository.get_product_by_id(product_id)
