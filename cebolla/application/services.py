# cebolla/application/services.py
from typing import List, Union
from domain.models import Product, Order
from domain.repositories import IProductRepository
from domain.services import DiscountService
from application.dtos import OrderResultDTO

# --- Servicio de Productos ---
class ProductService:
    """
    Servicio de aplicación para gestionar productos.
    No conoce la implementación del repositorio, solo la interfaz.
    """
    def __init__(self, product_repository: IProductRepository):
        # Inyección de dependencias: Recibe una implementación de la interfaz.
        self._repository = product_repository

    def get_available_products(self) -> List[Product]:
        """Coordina la obtención de todos los productos."""
        print("  (AppService: Solicitando lista de productos...)")
        return self._repository.get_all_products()

    def find_product_by_id(self, product_id: str) -> Union[Product, None]:
        """Coordina la búsqueda de un producto por ID."""
        print(f"  (AppService: Solicitando producto '{product_id}'...)")
        return self._repository.get_product_by_id(product_id)

# --- Servicio de Pedidos ---
class OrderService:
    """
    Servicio de aplicación para procesar pedidos.
    Orquesta el caso de uso, delegando la lógica de negocio a servicios de dominio.
    """
    def __init__(self, discount_service: DiscountService): # <-- 2. Inyectar dependencia
        self._discount_service = discount_service

    def process_order(self, order: Order) -> OrderResultDTO:
        """
        Procesa un pedido, calcula costos y delega el cálculo de descuentos.
        """
        print("\n  (AppService: Procesando pedido...)")
        
        subtotal = sum(item.product.price * item.quantity for item in order.items)
        total_items = sum(item.quantity for item in order.items)
        
        # 3. Delegar el cálculo del descuento al servicio de dominio
        discount = self._discount_service.calculate_discount_for_order(order)
            
        total = subtotal - discount
        
        return OrderResultDTO(
            subtotal=subtotal,
            discount_applied=discount,
            total=total,
            total_items=total_items
        )
