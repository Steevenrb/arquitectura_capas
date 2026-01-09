# clean/use_cases/process_order_use_case.py
"""
CAPA DE CASOS DE USO (USE CASES)
================================
Responsabilidad: Orquestar la lógica de aplicación para procesar un pedido.
El caso de uso coordina el flujo pero delega la lógica de negocio a las entidades.
"""

from dataclasses import dataclass
from entities.order import Order


@dataclass
class OrderResultDTO:
    """
    Data Transfer Object para el resultado del pedido.
    Se usa para transferir datos entre capas sin exponer las entidades directamente.
    """
    total_items: int
    subtotal: float
    discount_applied: float
    total: float


class ProcessOrderUseCase:
    """
    Caso de Uso: Procesar un pedido y calcular su total.
    
    Este caso de uso:
    1. Recibe un pedido (entidad Order)
    2. Delega el cálculo de totales y descuentos a la entidad Order
    3. Retorna un DTO con los resultados
    """
    
    def execute(self, order: Order) -> OrderResultDTO:
        """
        Ejecuta el caso de uso de procesar pedido.
        
        Args:
            order: Entidad Order con los items del pedido
            
        Returns:
            OrderResultDTO con el desglose del pedido
        """
        print("\n  (UseCase: Ejecutando ProcessOrderUseCase...)")
        
        # La lógica de negocio está en la entidad Order, no aquí
        total_items = order.get_total_items()
        subtotal = order.get_subtotal()
        discount = order.calculate_discount()
        total = order.get_total()
        
        # Mostrar información sobre la aplicación del descuento
        if discount > 0:
            print(f"  (UseCase: ¡Descuento aplicado! {total_items} >= {Order.DISCOUNT_THRESHOLD})")
        else:
            print(f"  (UseCase: Sin descuento. {total_items} < {Order.DISCOUNT_THRESHOLD})")
        
        # Retornar un DTO, no la entidad directamente
        return OrderResultDTO(
            total_items=total_items,
            subtotal=subtotal,
            discount_applied=discount,
            total=total
        )
