# clean/use_cases/get_products_use_case.py
"""
CAPA DE CASOS DE USO (USE CASES)
================================
Responsabilidad: Contener la lógica de aplicación específica.
Los casos de uso orquestan el flujo de datos hacia y desde las entidades,
y dirigen a esas entidades a utilizar su lógica de negocio empresarial
para alcanzar los objetivos del caso de uso.

Los casos de uso NO dependen de frameworks, UI, o bases de datos.
Solo dependen de las entidades y de interfaces (abstracciones).
"""

from typing import List
from abc import ABC, abstractmethod
from entities.product import Product


class IProductRepository(ABC):
    """
    Interfaz (puerto) del repositorio de productos.
    Define el contrato que debe cumplir cualquier implementación.
    Esta interfaz pertenece a la capa de casos de uso, no a las capas externas.
    """
    
    @abstractmethod
    def get_all(self) -> List[Product]:
        """Obtiene todos los productos disponibles."""
        pass
    
    @abstractmethod
    def get_by_id(self, product_id: str) -> Product:
        """Obtiene un producto por su ID."""
        pass


class GetProductsUseCase:
    """
    Caso de Uso: Obtener la lista de productos disponibles.
    
    Este caso de uso coordina la obtención de productos del repositorio.
    """
    
    def __init__(self, product_repository: IProductRepository):
        """
        Constructor con inyección de dependencias.
        
        Args:
            product_repository: Implementación de la interfaz IProductRepository
        """
        self._repository = product_repository
    
    def execute(self) -> List[Product]:
        """
        Ejecuta el caso de uso.
        
        Returns:
            Lista de productos disponibles
        """
        print("  (UseCase: Ejecutando GetProductsUseCase...)")
        products = self._repository.get_all()
        return products


class GetProductByIdUseCase:
    """
    Caso de Uso: Obtener un producto específico por su ID.
    """
    
    def __init__(self, product_repository: IProductRepository):
        """Constructor con inyección de dependencias."""
        self._repository = product_repository
    
    def execute(self, product_id: str) -> Product:
        """
        Ejecuta el caso de uso.
        
        Args:
            product_id: ID del producto a buscar
            
        Returns:
            Producto encontrado o None si no existe
        """
        print(f"  (UseCase: Ejecutando GetProductByIdUseCase para '{product_id}'...)")
        return self._repository.get_by_id(product_id)
