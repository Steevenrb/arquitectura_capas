# cebolla/infrastructure/ui/console.py
from application.services import ProductService, OrderService
from application.dtos import OrderResultDTO
from domain.models import Order, OrderItem

class ConsoleUI:
    """
    Capa de presentación (UI) basada en consola.
    Depende de los servicios de aplicación, no directamente del dominio o los repositorios.
    """
    def __init__(self, product_service: ProductService, order_service: OrderService):
        # Inyección de dependencias de los servicios que necesita.
        self._product_service = product_service
        self._order_service = order_service

    def _display_order_details(self, order_result: OrderResultDTO):
        print("\n--- Ticket del Pedido ---")
        print(f"Total de artículos: {order_result.total_items}")
        print(f"Subtotal:          ${order_result.subtotal:.2f}")
        if order_result.discount_applied > 0:
            print(f"Descuento (10%):   -${order_result.discount_applied:.2f}")
        print("-------------------------")
        print(f"TOTAL A PAGAR:     ${order_result.total:.2f}")
        print("-------------------------\n")

    def _display_available_products(self):
        print("--- Productos Disponibles ---")
        products = self._product_service.get_available_products()
        for prod in products:
            print(f"- ID: {prod.id} | {prod.name} | ${prod.price:.2f}")
        print("-----------------------------\n")

    def run(self):
        """Función principal con flujo interactivo para crear un pedido."""
        collected_order_items = []
        self._display_available_products()
        
        while True:
            product_id = input("Ingrese el ID del producto (o escriba 'fin' para terminar): ").strip().upper()
            
            if product_id == 'FIN':
                break
            
            product = self._product_service.find_product_by_id(product_id)
            if not product:
                print(">>> Error: ID de producto no válido. Por favor, intente de nuevo.")
                continue
                
            while True:
                try:
                    quantity_str = input(f"Ingrese la cantidad para '{product.name}': ").strip()
                    quantity = int(quantity_str)
                    if quantity > 0:
                        break
                    else:
                        print(">>> Error: La cantidad debe ser un número positivo.")
                except ValueError:
                    print(">>> Error: Por favor, ingrese un número entero válido para la cantidad.")

            collected_order_items.append(OrderItem(product=product, quantity=quantity))
            print(f"'{product.name}' (x{quantity}) añadido al pedido.\n")
            
        if not collected_order_items:
            print("\nNo se añadieron productos. Finalizando programa.")
            return
            
        current_order = Order(items=collected_order_items)
        final_result = self._order_service.process_order(current_order)
        self._display_order_details(final_result)
