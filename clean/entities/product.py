# clean/entities/product.py
"""
CAPA DE ENTIDADES (ENTITIES)
===========================
Responsabilidad: Contener las entidades de negocio fundamentales y sus reglas.
Las entidades son objetos de negocio de la aplicación y no dependen de nada externo.
Son el núcleo más interno de Clean Architecture.
"""

from dataclasses import dataclass


@dataclass
class Product:
    """
    Entidad Product: Representa un producto en el sistema.
    
    Características:
    - Es inmutable (frozen=False por defecto, pero debería ser True en producción)
    - Contiene solo datos del negocio
    - No tiene dependencias externas
    - Puede tener métodos de validación o lógica de negocio interna
    """
    id: str
    name: str
    price: float
    
    def __post_init__(self):
        """Validaciones de la entidad."""
        if self.price < 0:
            raise ValueError("El precio no puede ser negativo")
        if not self.id or not self.name:
            raise ValueError("ID y nombre son obligatorios")
    
    def is_valid(self) -> bool:
        """Verifica si el producto es válido."""
        return bool(self.id and self.name and self.price >= 0)
