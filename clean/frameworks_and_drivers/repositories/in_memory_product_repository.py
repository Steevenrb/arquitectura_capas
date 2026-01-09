# clean/frameworks_and_drivers/repositories/in_memory_product_repository.py
"""
CAPA DE FRAMEWORKS Y DRIVERS - REPOSITORIES
==========================================
Responsabilidad: Implementaciones concretas de acceso a datos.
Esta es la capa más externa, que contiene detalles de implementación
como bases de datos, sistemas de archivos, APIs externas, etc.

En este caso, implementamos un repositorio en memoria.
"""

from typing import List
from entities.product import Product
from use_cases.get_products_use_case import IProductRepository


class InMemoryProductRepository(IProductRepository):
    """
    Implementación concreta del repositorio de productos usando almacenamiento en memoria.
    
    Esta clase implementa la interfaz IProductRepository definida en la capa de casos de uso.
    Es un detalle de implementación que puede ser reemplazado sin afectar las capas internas.
    """
    
    def __init__(self):
        """Inicializa el repositorio con datos de ejemplo."""
        self._products = [
            Product(id="001", name="Laptop", price=1200.00),
            Product(id="002", name="Mouse", price=25.00),
            Product(id="003", name="Teclado", price=75.00),
            Product(id="004", name="Monitor", price=300.00),
            Product(id="005", name="Webcam", price=80.00),
        ]
        print("  (Repository: Repositorio en memoria inicializado)")
    
    def get_all(self) -> List[Product]:
        """
        Obtiene todos los productos del repositorio.
        
        Returns:
            Lista de todos los productos
        """
        print(f"  (Repository: Recuperando {len(self._products)} productos...)")
        return self._products.copy()
    
    def get_by_id(self, product_id: str) -> Product:
        """
        Obtiene un producto por su ID.
        
        Args:
            product_id: ID del producto a buscar
            
        Returns:
            Producto encontrado
            
        Raises:
            ValueError: Si el producto no existe
        """
        print(f"  (Repository: Buscando producto con ID '{product_id}'...)")
        
        for product in self._products:
            if product.id == product_id:
                print(f"  (Repository: Producto '{product.name}' encontrado)")
                return product
        
        raise ValueError(f"Producto con ID '{product_id}' no encontrado")
