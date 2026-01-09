# clean/interface_adapters/presenters/console_presenter.py
"""
CAPA DE ADAPTADORES DE INTERFAZ - PRESENTERS
============================================
Responsabilidad: Formatear los datos de salida para ser mostrados por la UI.
Los presenters transforman los datos de los casos de uso en un formato
adecuado para la interfaz de usuario.
"""

from typing import List
from entities.product import Product
from use_cases.process_order_use_case import OrderResultDTO


class ConsolePresenter:
    """
    Presenter para la interfaz de consola.
    
    Transforma los datos de salida en un formato adecuado para
    mostrar en la consola.
    """
    
    @staticmethod
    def present_products(products: List[Product]) -> None:
        """
        Presenta la lista de productos en formato de consola.
        
        Args:
            products: Lista de productos a mostrar
        """
        print("\n" + "="*50)
        print("PRODUCTOS DISPONIBLES")
        print("="*50)
        
        if not products:
            print("No hay productos disponibles.")
            return
        
        for product in products:
            print(f"  [{product.id}] {product.name} - ${product.price:.2f}")
        
        print("="*50 + "\n")
    
    @staticmethod
    def present_order_result(result: OrderResultDTO) -> None:
        """
        Presenta el resultado del procesamiento de un pedido.
        
        Args:
            result: DTO con los datos del resultado del pedido
        """
        print("\n" + "="*50)
        print("RESUMEN DEL PEDIDO")
        print("="*50)
        print(f"  Cantidad total de artículos: {result.total_items}")
        print(f"  Subtotal:                    ${result.subtotal:.2f}")
        print(f"  Descuento aplicado:          ${result.discount_applied:.2f}")
        print(f"  TOTAL A PAGAR:               ${result.total:.2f}")
        print("="*50 + "\n")
    
    @staticmethod
    def present_error(message: str) -> None:
        """
        Presenta un mensaje de error.
        
        Args:
            message: Mensaje de error a mostrar
        """
        print(f"\n❌ ERROR: {message}\n")
    
    @staticmethod
    def present_info(message: str) -> None:
        """
        Presenta un mensaje informativo.
        
        Args:
            message: Mensaje a mostrar
        """
        print(f"\nℹ️  {message}\n")
