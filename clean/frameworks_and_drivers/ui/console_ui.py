# clean/frameworks_and_drivers/ui/console_ui.py
"""
CAPA DE FRAMEWORKS Y DRIVERS - UI
=================================
Responsabilidad: Implementar la interfaz de usuario específica.
Esta es la capa más externa que interactúa directamente con el usuario.

La UI no contiene lógica de negocio. Solo se encarga de:
1. Capturar entrada del usuario
2. Invocar controladores
3. Mostrar resultados usando presenters
"""

from typing import List, Tuple
from interface_adapters.controllers.product_controller import ProductController
from interface_adapters.controllers.order_controller import OrderController
from interface_adapters.presenters.console_presenter import ConsolePresenter
from entities.product import Product


class ConsoleUI:
    """
    Interfaz de usuario de consola.
    
    Esta clase es responsable de:
    - Mostrar menús y capturar entradas del usuario
    - Invocar controladores con los datos del usuario
    - Usar presenters para mostrar resultados
    """
    
    def __init__(
        self,
        product_controller: ProductController,
        order_controller: OrderController,
        presenter: ConsolePresenter
    ):
        """
        Constructor con inyección de dependencias.
        
        Args:
            product_controller: Controlador de productos
            order_controller: Controlador de pedidos
            presenter: Presenter para formatear salidas
        """
        self._product_controller = product_controller
        self._order_controller = order_controller
        self._presenter = presenter
    
    def run(self) -> None:
        """Ejecuta el bucle principal de la aplicación."""
        print("\n" + "="*60)
        print("  BIENVENIDO AL SISTEMA DE PEDIDOS")
        print("  Clean Architecture Implementation")
        print("="*60)
        
        while True:
            print("\n--- MENÚ PRINCIPAL ---")
            print("1. Ver productos disponibles")
            print("2. Realizar un pedido")
            print("3. Salir")
            
            choice = input("\nSeleccione una opción: ").strip()
            
            if choice == "1":
                self._show_products()
            elif choice == "2":
                self._make_order()
            elif choice == "3":
                print("\n¡Gracias por usar el sistema! Hasta luego.\n")
                break
            else:
                self._presenter.present_error("Opción no válida. Por favor, intente de nuevo.")
    
    def _show_products(self) -> None:
        """Muestra la lista de productos disponibles."""
        products = self._product_controller.get_all_products()
        self._presenter.present_products(products)
    
    def _make_order(self) -> None:
        """Proceso para realizar un pedido."""
        # 1. Obtener productos disponibles
        products = self._product_controller.get_all_products()
        
        if not products:
            self._presenter.present_error("No hay productos disponibles.")
            return
        
        # 2. Mostrar productos
        self._presenter.present_products(products)
        
        # 3. Capturar los items del pedido
        order_items = self._capture_order_items(products)
        
        if not order_items:
            self._presenter.present_info("Pedido cancelado.")
            return
        
        # 4. Procesar el pedido a través del controlador
        try:
            result = self._order_controller.process_order(order_items)
            
            # 5. Mostrar el resultado usando el presenter
            self._presenter.present_order_result(result)
            
        except Exception as e:
            self._presenter.present_error(f"Error al procesar el pedido: {str(e)}")
    
    def _capture_order_items(self, products: List[Product]) -> List[Tuple[Product, int]]:
        """
        Captura los items del pedido del usuario.
        
        Args:
            products: Lista de productos disponibles
            
        Returns:
            Lista de tuplas (producto, cantidad)
        """
        order_items = []
        
        print("\n--- CONSTRUCCIÓN DEL PEDIDO ---")
        print("(Ingrese el ID del producto y la cantidad. Escriba 'fin' para terminar)")
        
        while True:
            product_id = input("\nID del producto (o 'fin' para terminar): ").strip()
            
            if product_id.lower() == 'fin':
                break
            
            # Buscar el producto
            product = self._product_controller.get_product_by_id(product_id)
            
            if product is None:
                self._presenter.present_error(f"Producto '{product_id}' no encontrado.")
                continue
            
            # Capturar cantidad
            try:
                quantity_str = input(f"Cantidad de '{product.name}': ").strip()
                quantity = int(quantity_str)
                
                if quantity <= 0:
                    self._presenter.present_error("La cantidad debe ser mayor a 0.")
                    continue
                
                order_items.append((product, quantity))
                print(f"✓ Agregado: {quantity} x {product.name}")
                
            except ValueError:
                self._presenter.present_error("Cantidad inválida. Debe ser un número entero.")
        
        return order_items
