# /models.py
#-------------------
# Capa de Modelos (Data Transfer Objects)
#-------------------
# Responsabilidad: Definir la estructura de los objetos de datos que se comunican
# entre las capas. No tienen lógica, solo datos.
# El uso de dataclasses simplifica su declaración.

from dataclasses import dataclass
from typing import List

@dataclass
class Product:
    """Representa un producto con su información básica."""
    id: str
    name: str
    price: float

@dataclass
class OrderItem:
    """Representa una línea de un pedido."""
    product: Product
    quantity: int

@dataclass
class Order:
    """Representa un pedido completo, compuesto por varios items."""
    items: List[OrderItem]

@dataclass
class OrderResult:
    """Representa el resultado del procesamiento de un pedido."""
    total_items: int
    subtotal: float
    discount_applied: float
    total: float
