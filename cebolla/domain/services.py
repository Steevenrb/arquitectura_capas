# cebolla/domain/services.py
from domain.models import Order

class DiscountService:
    """
    Servicio de Dominio para gestionar la lógica de descuentos.
    
    Esta lógica es parte del núcleo de negocio. No sabe nada sobre
    bases de datos, APIs o la interfaz de usuario. Opera exclusivamente
    con entidades del dominio.
    """
    
    _TECH_KEYWORDS = ["teclado", "mouse", "monitor"]
    _TECH_DISCOUNT_THRESHOLD = 2
    _TECH_DISCOUNT_PERCENTAGE = 0.15

    def calculate_discount_for_order(self, order: Order) -> float:
        """
        Calcula el descuento aplicable a un pedido basado en reglas de negocio complejas.
        
        Regla: Si hay 2 o más productos 'tech', se aplica un 15% de descuento
        sobre el subtotal de esos productos tecnológicos.
        """
        print("    (DomainService: Ejecutando lógica de descuento tecnológico...)")
        
        # Filtrar los items que son tecnológicos y calcular su cantidad y subtotal
        tech_items = [
            item for item in order.items 
            if any(keyword in item.product.name.lower() for keyword in self._TECH_KEYWORDS)
        ]
        
        quantity_of_tech_items = sum(item.quantity for item in tech_items)
        
        # Aplicar la regla de negocio
        if quantity_of_tech_items >= self._TECH_DISCOUNT_THRESHOLD:
            print(f"    (DomainService: ¡Regla cumplida! {quantity_of_tech_items} >= {self._TECH_DISCOUNT_THRESHOLD} productos tech.)")
            subtotal_of_tech_items = sum(item.product.price * item.quantity for item in tech_items)
            discount = subtotal_of_tech_items * self._TECH_DISCOUNT_PERCENTAGE
            return discount
            
        print(f"    (DomainService: Regla no cumplida. {quantity_of_tech_items} < {self._TECH_DISCOUNT_THRESHOLD} productos tech.)")
        return 0.0
