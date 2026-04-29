# Análisis de Recompra y Comportamiento de Compra en Supermercado

## Resumen Ejecutivo

Este proyecto analiza el comportamiento de compra en supermercado usando datos de órdenes, productos, pasillos y departamentos. El enfoque no es solo exploratorio: se plantea como un sistema de analítica retail para entender patrones de demanda, recompra y composición de cesta.

El objetivo es identificar cuándo compran los clientes, qué productos dominan las órdenes, qué artículos se recompran con mayor frecuencia y qué categorías generan hábitos de consumo repetido.

## Problema de Negocio

Un negocio de supermercado necesita entender los patrones de compra para mejorar inventario, acomodo de productos, estrategia comercial y retención.

Preguntas centrales:

- ¿En qué días y horas se concentran las órdenes?
- ¿Qué productos se compran con mayor frecuencia?
- ¿Qué productos tienen mayor tasa de recompra?
- ¿Qué pasillos y departamentos impulsan compras recurrentes?
- ¿Qué revela el tamaño de cesta sobre el comportamiento del cliente?

## Objetivo Técnico

Construir un flujo reproducible que integre varias tablas transaccionales y produzca insights accionables sobre comportamiento de compra.

## Dataset

El proyecto usa cinco archivos CSV relacionales:

| Archivo | Descripción |
|---|---|
| `instacart_orders.csv` | Datos de órdenes: usuario, secuencia, día, hora y días desde la orden anterior |
| `order_products.csv` | Productos dentro de cada orden, posición en carrito y bandera de recompra |
| `products.csv` | Catálogo de productos |
| `aisles.csv` | Catálogo de pasillos |
| `departments.csv` | Catálogo de departamentos |

Los archivos usan delimitador `;` y se cargan desde `data/`.

## Metodología

### 1. Carga y Validación

Se cargan las tablas, se validan columnas esperadas, se revisan duplicados y se normalizan campos numéricos.

### 2. Integración de Datos

Las líneas de producto por orden se enriquecen con:

- nombre del producto
- pasillo
- departamento
- variables temporales de la orden
- identificador de cliente

Esto crea una tabla analítica única para análisis de cesta y recompra.

### 3. Análisis Temporal

Las órdenes se agrupan por día de semana y hora para detectar ciclos de demanda y ventanas pico.

### 4. Análisis de Cesta

Se calcula el número de productos por orden para entender la distribución del tamaño de cesta.

### 5. Demanda por Producto

Se identifican los productos más comprados por frecuencia total.

### 6. Análisis de Recompra

Se calculan tasas de recompra por producto, pasillo y departamento. Esto separa popularidad de hábito: no todo lo más comprado es necesariamente lo que más se recompra proporcionalmente.

## Resultados

El análisis genera:

- volumen de órdenes por día y hora
- distribución del tamaño de cesta
- productos más comprados
- productos con mayor tasa de recompra
- tasas de recompra por pasillo y departamento
- tabla analítica integrada para análisis avanzado

## Insights

El comportamiento de supermercado suele concentrarse alrededor de productos de consumo habitual. La frecuencia identifica volumen de demanda; la tasa de recompra identifica fuerza de hábito.

Esa diferencia es clave para decisiones de inventario, promociones y retención.

## Impacto

Este proyecto puede apoyar:

- planeación de inventario
- acomodo de productos
- estrategias de recompra
- campañas de retención
- análisis por categoría
- modelado de ciclo de vida del cliente

## Estructura del Repositorio

```text
grocery-reorder-behavior-analysis/
├── data/
├── notebooks/
│   ├── project_EN.ipynb
│   └── project_ES.ipynb
├── src/
│   └── analysis.py
├── reports/
│   └── figures/
├── README.md
├── README_EN.md
├── README_ES.md
├── docs/
├── requirements.txt
└── .gitignore
```

## Cómo Ejecutar

```bash
pip install -r requirements.txt
jupyter notebook notebooks/project_ES.ipynb
```

## Próximos Pasos

1. Agregar reglas de asociación entre productos.
2. Construir un modelo de predicción de recompra.
3. Segmentar clientes por comportamiento de cesta.
4. Crear variables de retención por usuario.
5. Desplegar un dashboard para decisiones comerciales.
