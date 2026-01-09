# cebolla/application/dtos.py
from dataclasses import dataclass

@dataclass
class OrderResultDTO:
    """
    Data Transfer Object (DTO) para representar el resultado de un pedido.
    Se utiliza para comunicar datos entre la capa de aplicación y las capas externas (UI).
    """
    total_items: int
    subtotal: float
    discount_applied: float
    total: float
