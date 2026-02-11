# Actividad 5.2: Ejercicio de programacion 2 y analisis estatico

- **Materia:** Pruebas de Software y Aseguramiento de la Calidad
- **Alumno:** Erick Fernando Holguin Pardavell - Matricula: A01797412
- **Fecha:** 10 Febrero 2026


## Evidencias

Las evidencias del codigo corriendo correctamente se encuentran en la carpeta `evidencias/`:

| Archivo | Descripcion |
|---------|-------------|
| `pylint-evidencia.png` | Captura de pantalla de pylint con calificacion 10/10 |
| `flake8-evidencia.png` | Captura de pantalla de flake8 sin errores |
| `req3-archivo-no-existe.png` | Captura de error al pasar un archivo inexistente |
| `req3-data-invalida.png` | Captura de warnings con datos invalidos en el JSON |
| `SalesResults.txt` | Archivo de resultados generado por el programa |

## Descripcion

Programa en Python que calcula el costo total de ventas a partir de dos archivos JSON:
un catalogo de precios y un registro de ventas. Los resultados se muestran en la terminal
y se guardan en un archivo `SalesResults.txt`.

## Estructura del proyecto

```
A01797412_A5.2/
├── compute_sales.py       # Programa principal
├── priceCatalogue.json    # Catalogo de precios de productos
├── salesRecord.json       # Registro de ventas
├── SalesResults.txt       # Archivo de resultados generado
├── evidencias/            # Capturas de pantalla y evidencias
│   ├── pylint-evidencia.png
│   ├── flake8-evidencia.png
│   ├── req3-archivo-no-existe.png
│   ├── req3-data-invalida.png
│   └── SalesResults.txt
├── README.md              # Este archivo
└── venv/                  # Entorno virtual de Python
```

## Requisitos

- Python 3.x
- flake8 (analisis estatico PEP8)
- pylint (analisis estatico)

## Instalacion

```bash
python3 -m venv venv
source venv/bin/activate
pip install flake8 pylint
```

## Uso

```bash
python compute_sales.py priceCatalogue.json salesRecord.json
```

## Formato de archivos de entrada

### priceCatalogue.json

Arreglo JSON con objetos que contienen `title` (nombre del producto) y `price` (precio unitario):

```json
[
    {"title": "Laptop", "price": 15000.00},
    {"title": "Mouse", "price": 250.50},
    {"title": "Keyboard", "price": 450.00}
]
```

### salesRecord.json

Arreglo JSON con objetos que contienen `Product` (nombre del producto) y `Quantity` (cantidad vendida):

```json
[
    {"Product": "Laptop", "Quantity": 3},
    {"Product": "Mouse", "Quantity": 10},
    {"Product": "Keyboard", "Quantity": 5}
]
```

## Manejo de errores y validaciones

El programa implementa las siguientes validaciones para que **no truene** ante datos incorrectos:

1. **Archivo inexistente:** Si un archivo JSON no existe, muestra un error descriptivo y continua con una lista vacia.
2. **JSON invalido:** Si el archivo tiene formato JSON mal formado, muestra el error y continua.
3. **Producto no encontrado en catalogo:** Si un registro de venta referencia un producto que no existe en el catalogo, muestra un warning y salta ese registro.
4. **Cantidad no numerica:** Si la cantidad vendida no es un numero valido (ej. `"three"`), muestra un warning y salta ese registro.
5. **Precio negativo:** Si un producto tiene precio negativo, se ignora del catalogo con un warning.
6. **Cantidad negativa:** Si una venta tiene cantidad negativa, se salta con un warning.
7. **Campos faltantes:** Si un registro no tiene los campos requeridos (`title`/`price` o `Product`/`Quantity`), se salta con un warning.

En todos los casos, el programa **no se detiene** y continua procesando el resto de los registros validos.

## Pruebas realizadas

### Prueba 1: Ejecucion normal con datos validos e invalidos

El archivo `salesRecord.json` incluye intencionalmente 2 registros con datos invalidos para
probar el manejo de errores:
- Un producto que no existe en el catalogo (`"InvalidProduct"`)
- Una cantidad no numerica (`"Quantity": "three"`)

**Comando:**

```bash
python compute_sales.py priceCatalogue.json salesRecord.json
```

**Salida en terminal:**

```
Warning: Product 'InvalidProduct' not found in catalogue. Skipping.
Warning: Could not process sale entry {'Product': 'Keyboard', 'Quantity': 'three'}: invalid literal for int() with base 10: 'three'
============================================================
             SALES RESULTS REPORT
============================================================

Product                Qty   Unit Price     Subtotal
------------------------------------------------------------
Laptop                   3 $  15,000.00 $  45,000.00
Mouse                   10 $     250.50 $   2,505.00
Keyboard                 5 $     450.00 $   2,250.00
Monitor                  2 $   5,500.00 $  11,000.00
USB Cable               20 $     120.00 $   2,400.00
Headphones               7 $     890.00 $   6,230.00
Webcam                   4 $   1,200.00 $   4,800.00
Desk Chair               1 $   3,500.00 $   3,500.00
External HDD             3 $   1,800.00 $   5,400.00
Printer                  2 $   4,200.00 $   8,400.00
Laptop                   1 $  15,000.00 $  15,000.00
Mouse                    5 $     250.50 $   1,252.50
Monitor                  1 $   5,500.00 $   5,500.00
------------------------------------------------------------
TOTAL                                   $ 113,237.50
============================================================

Time elapsed: 0.0001 seconds
```

**Resultado:** Los datos invalidos generan warnings en consola y la ejecucion continua
correctamente. El total calculado es **$113,237.50**.

### Prueba 2: Ejecucion sin argumentos

**Comando:**

```bash
python compute_sales.py
```

**Salida:**

```
Usage: python compute_sales.py priceCatalogue.json salesRecord.json
```

**Resultado:** Muestra el mensaje de uso correcto y termina.

### Prueba 3: Archivo inexistente

**Comando:**

```bash
python compute_sales.py noexiste.json salesRecord.json
```

**Salida:**

```
Error: File 'noexiste.json' not found.
```

**Resultado:** Maneja el error de archivo no encontrado correctamente sin detenerse.

## Analisis estatico

### flake8

```bash
flake8 compute_sales.py
```

**Resultado:** Sin errores. El programa cumple con PEP8.

### pylint

```bash
pylint compute_sales.py
```

**Resultado:**

```
--------------------------------------------------------------------
Your code has been rated at 10.00/10
```

## Requisitos cubiertos

| Requisito | Descripcion | Estado |
|-----------|-------------|--------|
| Req 1 | Recibir dos archivos JSON como parametros de linea de comandos | Cumplido |
| Req 2 | Calcular costo total e imprimir en pantalla y en SalesResults.txt | Cumplido |
| Req 3 | Manejar datos invalidos con mensajes de error sin detener la ejecucion | Cumplido |
| Req 4 | Nombre del programa: compute_sales.py | Cumplido |
| Req 5 | Invocacion: python compute_sales.py priceCatalogue.json salesRecord.json | Cumplido |
| Req 6 | Soportar archivos de cientos a miles de registros | Cumplido |
| Req 7 | Mostrar tiempo de ejecucion al final | Cumplido |
| Req 8 | Cumplir con PEP8 | Cumplido |

## Practicas aplicadas

1. **Estructuras de control** - Ciclos for, condicionales if/else para validacion
2. **Entrada/salida por consola** - Lectura de argumentos con sys.argv, impresion con print
3. **Computo matematico** - Calculo de subtotales y total general
4. **Manejo de archivos** - Lectura de JSON y escritura de archivo de resultados
5. **Manejo de errores** - try/except para archivos invalidos, datos corruptos y tipos incorrectos
