# cebolla/domain/models.py

from dataclasses import dataclass
from typing import List

@dataclass
class Product:
    """
    Representa un producto. Es una entidad central del dominio.
    No tiene dependencias externas.
    """
    id: str
    name: str
    price: float

@dataclass
class OrderItem:
    """
    Representa una línea de un pedido. Es parte del agregado 'Order'.
    """
    product: Product
    quantity: int

@dataclass
class Order:
    """
    Representa un pedido completo. Es una entidad raíz de agregado.
    Contiene la lógica de negocio que podría afectarle directamente.
    """
    items: List[OrderItem]

