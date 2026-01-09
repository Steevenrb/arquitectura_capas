# Arquitecturas de Software - Comparación de Patrones

Este proyecto implementa la misma aplicación de gestión de pedidos utilizando tres arquitecturas diferentes para demostrar sus diferencias conceptuales y prácticas.

## 📋 Descripción

Sistema de gestión de productos y pedidos que permite:
- Ver productos disponibles
- Crear pedidos con múltiples items
- Aplicar descuentos según reglas de negocio
- Calcular totales y generar resumen de pedidos

## 🏗️ Arquitecturas Implementadas

### 1. **Arquitectura en Capas (layers/)**
Implementación tradicional con capas lineales:
- **Presentación**: Interfaz de usuario (consola)
- **Servicios**: Lógica de negocio
- **Acceso a Datos**: Repositorios
- **Modelo**: DTOs y estructuras de datos

**Flujo**: Presentación → Servicios → Acceso a Datos → Modelo

### 2. **Arquitectura Hexagonal/Onion (cebolla/)**
Implementación con inversión de dependencias:
- **Domain**: Núcleo con entidades, interfaces y servicios de dominio
- **Application**: Servicios de aplicación y DTOs
- **Infrastructure**: Implementaciones concretas (UI, repositorios)

**Flujo**: Infrastructure → Application → Domain (dependencias hacia el centro)

### 3. **Clean Architecture (clean/)**
Implementación siguiendo los principios de Robert C. Martin:
- **Entities**: Entidades de negocio con lógica
- **Use Cases**: Casos de uso específicos
- **Interface Adapters**: Controllers, Presenters, Gateways
- **Frameworks & Drivers**: UI, Base de datos, dispositivos externos

**Flujo**: Frameworks → Adapters → Use Cases → Entities (dependencias hacia adentro)

## 🚀 Cómo Ejecutar

### Requisitos
- Python 3.8 o superior

### Ejecutar cada implementación

**Arquitectura en Capas:**
```bash
cd layers
python main.py
```

**Arquitectura Hexagonal/Onion:**
```bash
cd cebolla
python main.py
```

**Clean Architecture:**
```bash
cd clean
python main.py
```

## 📊 Comparación de Arquitecturas

| Aspecto | Capas | Hexagonal | Clean |
|---------|-------|-----------|-------|
| **Complejidad** | Baja | Media | Alta |
| **Testabilidad** | Baja | Alta | Muy Alta |
| **Separación de responsabilidades** | Media | Alta | Muy Alta |
| **Flexibilidad** | Baja | Alta | Muy Alta |
| **Curva de aprendizaje** | Baja | Media | Alta |
| **Mejor uso** | Apps simples | Apps medianas/grandes | Apps empresariales |

## 🎯 Diferencias Clave

### Ubicación de la Lógica de Negocio
- **Capas**: En servicios (funciones)
- **Hexagonal**: En servicios de dominio (clases)
- **Clean**: En entidades (métodos de clase)

### Dirección de Dependencias
- **Capas**: De arriba hacia abajo (lineal)
- **Hexagonal**: Hacia el dominio (circular)
- **Clean**: Hacia las entidades (circular)

### Uso de Interfaces
- **Capas**: No utiliza
- **Hexagonal**: Interfaces en el dominio
- **Clean**: Interfaces en use cases

## 📚 Conceptos Demostrados

- ✅ Separación de responsabilidades
- ✅ Principio de Inversión de Dependencias (DIP)
- ✅ Inyección de Dependencias
- ✅ Patrón Repository
- ✅ DTOs (Data Transfer Objects)
- ✅ Entidades de dominio
- ✅ Casos de uso
- ✅ Controllers y Presenters

## 🎓 Propósito Académico

Este proyecto fue desarrollado como parte del curso de Arquitectura de Software para demostrar las diferencias prácticas entre distintos patrones arquitectónicos y sus aplicaciones en el desarrollo de software.

## 📝 Autor

Proyecto académico - Universidad ISOW VIII
Curso: Arquitectura de Software - Parcial III
