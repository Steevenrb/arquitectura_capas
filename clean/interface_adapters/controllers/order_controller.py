# clean/interface_adapters/controllers/order_controller.py
"""
CAPA DE ADAPTADORES DE INTERFAZ - CONTROLLERS
=============================================
Responsabilidad: Recibir la entrada del usuario, convertirla en comandos
para los casos de uso, y coordinar la presentación.
"""

from typing import List, Tuple
from entities.order import Order, OrderItem
from entities.product import Product
from use_cases.process_order_use_case import ProcessOrderUseCase, OrderResultDTO


class OrderController:
    """
    Controlador de Pedidos.
    
    Coordina las interacciones relacionadas con pedidos entre
    la UI y los casos de uso.
    """
    
    def __init__(self, process_order_use_case: ProcessOrderUseCase):
        """
        Constructor con inyección de dependencias.
        
        Args:
            process_order_use_case: Caso de uso para procesar pedidos
        """
        self._process_order_use_case = process_order_use_case
    
    def process_order(self, items_data: List[Tuple[Product, int]]) -> OrderResultDTO:
        """
        Procesa un pedido a partir de datos de entrada.
        
        Este método convierte los datos de entrada (tuplas de producto y cantidad)
        en entidades del dominio (Order con OrderItems) y luego invoca el caso de uso.
        
        Args:
            items_data: Lista de tuplas (producto, cantidad)
            
        Returns:
            OrderResultDTO con el resultado del procesamiento
        """
        print("  (Controller: Construyendo pedido desde datos de entrada...)")
        
        # Convertir los datos de entrada en entidades del dominio
        order_items = [
            OrderItem(product=product, quantity=quantity)
            for product, quantity in items_data
        ]
        
        # Crear la entidad Order
        order = Order(items=order_items)
        
        # Invocar el caso de uso
        return self._process_order_use_case.execute(order)
