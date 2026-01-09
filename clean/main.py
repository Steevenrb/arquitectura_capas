# clean/main.py
"""
PUNTO DE ENTRADA PRINCIPAL (COMPOSITION ROOT)
=============================================
Responsabilidad: Componer todas las dependencias y arrancar la aplicación.

Este es el único lugar donde se conocen las implementaciones concretas.
Aquí se "cablean" todas las dependencias siguiendo el principio de
Dependency Inversion (las capas internas no dependen de las externas).

Clean Architecture - Flujo de dependencias:
    
    Frameworks/Drivers (UI, DB) 
           ↓ depende de
    Interface Adapters (Controllers, Presenters, Gateways)
           ↓ depende de
    Use Cases (Application Business Rules)
           ↓ depende de
    Entities (Enterprise Business Rules)

Las dependencias apuntan HACIA ADENTRO (hacia las entidades).
"""

# Capa más externa: Frameworks and Drivers
from frameworks_and_drivers.repositories.in_memory_product_repository import InMemoryProductRepository
from frameworks_and_drivers.ui.console_ui import ConsoleUI

# Capa de Interface Adapters
from interface_adapters.controllers.product_controller import ProductController
from interface_adapters.controllers.order_controller import OrderController
from interface_adapters.presenters.console_presenter import ConsolePresenter

# Capa de Use Cases
from use_cases.get_products_use_case import GetProductsUseCase, GetProductByIdUseCase
from use_cases.process_order_use_case import ProcessOrderUseCase


def main():
    """
    Función principal que compone todas las dependencias.
    
    Este es el 'Composition Root' donde se ensambla toda la aplicación.
    Sigue el patrón de inyección de dependencias de forma manual.
    """
    print("\n" + "="*60)
    print("  INICIALIZANDO CLEAN ARCHITECTURE APPLICATION")
    print("="*60 + "\n")
    
    # ==========================================
    # 1. FRAMEWORKS AND DRIVERS LAYER
    # ==========================================
    # Crear implementaciones concretas de la capa más externa
    
    print("📦 Inicializando capa de Frameworks and Drivers...")
    product_repository = InMemoryProductRepository()
    
    # ==========================================
    # 2. USE CASES LAYER
    # ==========================================
    # Crear casos de uso inyectando las interfaces (el repositorio implementa la interfaz)
    
    print("\n🎯 Inicializando capa de Use Cases...")
    get_products_use_case = GetProductsUseCase(product_repository)
    get_product_by_id_use_case = GetProductByIdUseCase(product_repository)
    process_order_use_case = ProcessOrderUseCase()
    
    # ==========================================
    # 3. INTERFACE ADAPTERS LAYER
    # ==========================================
    # Crear controladores y presenters
    
    print("\n🔌 Inicializando capa de Interface Adapters...")
    product_controller = ProductController(
        get_products_use_case=get_products_use_case,
        get_product_by_id_use_case=get_product_by_id_use_case
    )
    order_controller = OrderController(
        process_order_use_case=process_order_use_case
    )
    presenter = ConsolePresenter()
    
    # ==========================================
    # 4. FRAMEWORKS AND DRIVERS LAYER (UI)
    # ==========================================
    # Crear la interfaz de usuario
    
    print("\n🖥️  Inicializando UI...")
    console_ui = ConsoleUI(
        product_controller=product_controller,
        order_controller=order_controller,
        presenter=presenter
    )
    
    print("\n✅ Aplicación inicializada correctamente")
    print("="*60)
    
    # ==========================================
    # 5. EJECUTAR LA APLICACIÓN
    # ==========================================
    console_ui.run()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido por el usuario. Adiós.\n")
    except Exception as e:
        print(f"\n\n❌ Error fatal: {e}\n")
        raise
