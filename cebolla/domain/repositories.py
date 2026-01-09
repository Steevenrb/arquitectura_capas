# cebolla/domain/repositories.py
from abc import ABC, abstractmethod
from typing import List, Union
from domain.models import Product

class IProductRepository(ABC):
    """
    Interfaz (contrato) para el repositorio de productos.
    Define las operaciones que la capa de aplicación puede realizar sobre los productos,
    sin conocer la implementación subyacente (base de datos, API, en memoria, etc.).
    La capa de dominio posee esta abstracción.
    """
    
    @abstractmethod
    def get_product_by_id(self, product_id: str) -> Union[Product, None]:
        """Busca un producto por su ID."""
        pass

    @abstractmethod
    def get_all_products(self) -> List[Product]:
        """Devuelve todos los productos."""
        pass
