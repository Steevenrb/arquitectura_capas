# /servicios/order_service.py
#-------------------
# Capa de Servicio de Pedidos (Order Service Layer)
#-------------------
# Responsabilidad: Aplicar las reglas de negocio sobre un objeto de pedido ya construido.
# Recibe un objeto de dominio rico y completo de la capa superior.

from modelo.models import Order, OrderResult

# --- REGLA DE NEGOCIO DEFINIDA AQUÍ ---
DISCOUNT_THRESHOLD_QUANTITY = 3  # Cantidad de artículos para aplicar el descuento
DISCOUNT_PERCENTAGE = 0.10       # 10% de descuento

def process_order(order: Order) -> OrderResult:
    """
    Procesa un pedido ya construido, calcula costos y aplica descuentos según las reglas de negocio.
    
    Args:
        order: Un objeto Order que contiene la lista de items del pedido, ya con los detalles del producto.
                     
    Returns:
        Un objeto OrderResult con el desglose del pedido.
    """
    print("\n  (Servicio de Pedidos: Procesando pedido recibido...)")
    
    # 1. Calcular subtotal y cantidad total de artículos.
    # Ahora opera directamente sobre el objeto Order que ya viene completo.
    subtotal = sum(item.product.price * item.quantity for item in order.items)
    total_items = sum(item.quantity for item in order.items)
    
    # 2. Aplicar la regla de negocio
    discount = 0.0
    if total_items >= DISCOUNT_THRESHOLD_QUANTITY:
        print(f"  (Servicio de Pedidos: ¡Regla cumplida! {total_items} >= {DISCOUNT_THRESHOLD_QUANTITY}. Aplicando descuento.)")
        discount = subtotal * DISCOUNT_PERCENTAGE
    else:
        print(f"  (Servicio de Pedidos: Regla no cumplida. {total_items} < {DISCOUNT_THRESHOLD_QUANTITY}. Sin descuento.)")
        
    # 3. Calcular total final
    total = subtotal - discount
    
    # 4. Devolver un objeto de resultado explícito
    return OrderResult(
        subtotal=subtotal,
        discount_applied=discount,
        total=total,
        total_items=total_items
    )

