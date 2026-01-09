# /presentacion/presentation.py
#-------------------
# Capa de Presentación (Presentation Layer)
#-------------------
# Responsabilidad: Interactuar con el usuario final.
# Es la capa más externa y solo debe comunicarse con los servicios.
# Ahora construye el objeto de dominio completo para enviarlo al servicio de pedidos.

from servicios import product_service
from servicios import order_service
from modelo.models import Order, OrderItem, OrderResult # Importar Order y OrderItem

def display_order_details(order_result: OrderResult):
    """Formatea y muestra el resultado de un pedido al usuario usando el objeto OrderResult."""
    print("\n--- Ticket del Pedido ---")
    print(f"Total de artículos: {order_result.total_items}")
    print(f"Subtotal:          ${order_result.subtotal:.2f}")
    if order_result.discount_applied > 0:
        print(f"Descuento (10%):   -${order_result.discount_applied:.2f}")
    print("-------------------------")
    print(f"TOTAL A PAGAR:     ${order_result.total:.2f}")
    print("-------------------------\n")

def display_available_products():
    """Muestra al usuario los productos disponibles llamando al servicio de productos."""
    print("--- Productos Disponibles ---")
    # Llama al servicio, no al repositorio
    products = product_service.get_available_products()
    for prod in products:
        print(f"- ID: {prod.id} | {prod.name} | ${prod.price:.2f}")
    print("-----------------------------\n")

def main():
    """Función principal con flujo interactivo para crear un pedido."""
    
    # La presentación ahora construirá la lista de OrderItem para formar el objeto Order.
    collected_order_items = []
    display_available_products()
    
    while True:
        product_id = input("Ingrese el ID del producto (o escriba 'fin' para terminar): ").strip().upper()
        
        if product_id == 'FIN':
            break
        
        # Usa el servicio de productos para obtener el objeto Product completo.
        product = product_service.find_product_by_id(product_id)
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

        # Crea un OrderItem y lo añade a la lista.
        collected_order_items.append(OrderItem(product=product, quantity=quantity))
        print(f"'{product.name}' (x{quantity}) añadido al pedido.\n")
        
    if not collected_order_items:
        print("\nNo se añadieron productos. Finalizando programa.")
        return
        
    # Crea el objeto Order completo.
    current_order = Order(items=collected_order_items)

    # Envía el objeto Order completo al servicio de pedidos.
    final_result = order_service.process_order(current_order)
    
    # Mostrar el resultado final
    display_order_details(final_result)


if __name__ == "__main__":
    main()
