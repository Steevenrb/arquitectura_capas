# cebolla/main.py
from infrastructure.repositories.in_memory_product_repository import InMemoryProductRepository
from infrastructure.ui.console import ConsoleUI
from application.services import ProductService, OrderService
from domain.services import DiscountService

def main():
    """
    Punto de entrada principal y 'Composition Root'.
    Aquí es donde se 'cablean' las dependencias concretas.
    """
    # 1. Crear implementaciones y servicios de dominio
    product_repo_impl = InMemoryProductRepository()
    discount_service = DiscountService()  # <-- Crear instancia del servicio de dominio

    # 2. Crear instancias de los servicios de aplicación
    # Se inyectan las dependencias necesarias.
    product_service = ProductService(product_repo_impl)
    order_service = OrderService(discount_service) # <-- Inyectar el servicio de dominio

    # 3. Crear la instancia de la UI
    # Se inyectan los servicios de aplicación en la UI.
    ui = ConsoleUI(product_service, order_service)

    # 4. Ejecutar la aplicación
    try:
        ui.run()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario. Adiós.")

if __name__ == "__main__":
    main()

