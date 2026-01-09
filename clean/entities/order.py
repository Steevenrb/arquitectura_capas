# clean/entities/order.py
"""
CAPA DE ENTIDADES (ENTITIES)
===========================
Responsabilidad: Contener las entidades de negocio fundamentales y sus reglas.
Order y OrderItem son entidades que encapsulan las reglas de negocio del pedido.
"""

from dataclasses import dataclass
from typing import List
from entities.product import Product


@dataclass
class OrderItem:
    """
    Entidad OrderItem: Representa un item individual dentro de un pedido.
    """
    product: Product
    quantity: int
    
    def __post_init__(self):
        """Validaciones de la entidad."""
        if self.quantity <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
    
    def get_subtotal(self) -> float:
        """Calcula el subtotal de este item."""
        return self.product.price * self.quantity


@dataclass
class Order:
    """
    Entidad Order: Representa un pedido completo.
    
    Esta entidad contiene la lógica de negocio relacionada con el pedido,
    como calcular totales y aplicar reglas de descuento.
    """
    items: List[OrderItem]
    
    # Reglas de negocio definidas como constantes de clase
    DISCOUNT_THRESHOLD = 3
    DISCOUNT_PERCENTAGE = 0.10
    
    def __post_init__(self):
        """Validaciones de la entidad."""
        if not self.items:
            raise ValueError("El pedido debe tener al menos un item")
    
    def get_total_items(self) -> int:
        """Calcula la cantidad total de artículos en el pedido."""
        return sum(item.quantity for item in self.items)
    
    def get_subtotal(self) -> float:
        """Calcula el subtotal del pedido (sin descuentos)."""
        return sum(item.get_subtotal() for item in self.items)
    
    def calculate_discount(self) -> float:
        """
        Calcula el descuento aplicable según las reglas de negocio.
        
        REGLA DE NEGOCIO: Si se compran 3 o más productos, se aplica 10% de descuento.
        """
        total_items = self.get_total_items()
        if total_items >= self.DISCOUNT_THRESHOLD:
            return self.get_subtotal() * self.DISCOUNT_PERCENTAGE
        return 0.0
    
    def get_total(self) -> float:
        """Calcula el total final del pedido (subtotal - descuento)."""
        return self.get_subtotal() - self.calculate_discount()
