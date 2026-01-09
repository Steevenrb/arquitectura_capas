# clean/interface_adapters/controllers/product_controller.py
"""
CAPA DE ADAPTADORES DE INTERFAZ - CONTROLLERS
=============================================
Responsabilidad: Recibir la entrada del usuario, invocar casos de uso,
y coordinar la presentación de resultados.

Los controladores convierten la entrada del usuario en un formato que
los casos de uso pueden entender, y coordinan la ejecución.
"""

from typing import List, Optional
from use_cases.get_products_use_case import GetProductsUseCase, GetProductByIdUseCase
from entities.product import Product


class ProductController:
    """
    Controlador de Productos.
    
    Coordina las interacciones relacionadas con productos entre
    la UI y los casos de uso.
    """
    
    def __init__(
        self,
        get_products_use_case: GetProductsUseCase,
        get_product_by_id_use_case: GetProductByIdUseCase
    ):
        """
        Constructor con inyección de dependencias.
        
        Args:
            get_products_use_case: Caso de uso para obtener todos los productos
            get_product_by_id_use_case: Caso de uso para obtener un producto por ID
        """
        self._get_products_use_case = get_products_use_case
        self._get_product_by_id_use_case = get_product_by_id_use_case
    
    def get_all_products(self) -> List[Product]:
        """
        Obtiene todos los productos disponibles.
        
        Returns:
            Lista de productos
        """
        print("  (Controller: Solicitando todos los productos...)")
        return self._get_products_use_case.execute()
    
    def get_product_by_id(self, product_id: str) -> Optional[Product]:
        """
        Obtiene un producto específico por su ID.
        
        Args:
            product_id: ID del producto
            
        Returns:
            Producto encontrado o None
        """
        print(f"  (Controller: Solicitando producto con ID '{product_id}'...)")
        try:
            return self._get_product_by_id_use_case.execute(product_id)
        except ValueError:
            return None
