# RutaSur Transportes

Sistema de consola en Python para gestionar clientes, buses, viajes, venta y anulación de pasajes, nóminas y reportes entre Concepción y Santiago (con paradas intermedias), usando archivos CSV relacionados por ID.

## Integrantes
Matías Ignacio Soto Balcázar

## Instalación
Instalar dependencias desde la carpeta del proyecto:
```bash
pip install -r requirements.txt
```

## Ejecución
Para cargar datos de prueba iniciales:
```bash
python cargar_datos_demo.py
```

Para iniciar el programa:
```bash
python main.py
```

## Organización del proyecto
- `config.py`: Rutas de los archivos CSV, codificación y constantes del sistema.
- `cliente.py`, `bus.py`, `ciudad.py`, `viaje.py`, `pasaje.py`: Clases del dominio con sus atributos, `__str__` y método `info()`.
- `clientes.py`, `buses.py`, `ciudades.py`, `viajes.py`, `pasajes.py`: Lectura y escritura de archivos CSV, validaciones de negocio, tramos, ocupación y recaudación.
- `algoritmos.py`: Implementación propia de Bubble Sort, búsqueda binaria por ID y búsqueda secuencial.
- `validaciones.py` y `tarifas.py`: Validación de RUT (módulo 11), patentes, fechas reales (incluyendo bisiestos), horas, conversión de enteros y cálculo proporcional de tarifas por tramo.
- `nomina.py`: Construcción de la nómina de pasajeros vigentes de un viaje y ordenamiento con Bubble Sort.
- `ui.py` y `main.py`: Interfaz en consola con `colorama` y menús por módulo.
- `cargar_datos_demo.py`: Script para poblar `data/` con datos de ejemplo.
- `data/`: Archivos CSV de `clientes`, `buses`, `ciudades`, `viajes` y `pasajes`.

## Estructuras de datos y algoritmos
El sistema se apoya en listas y diccionarios para manejar las entidades en memoria y cruzar relaciones por ID, junto con algoritmos implementados en el proyecto:

- **Bubble Sort:** Se utiliza para ordenar las listas de entidades por ID antes de buscar y para ordenar la nómina de pasajeros por apellido paterno, nombres o asiento (con desempates definidos), sin alterar el orden guardado en `pasajes.csv` ni depender solo de `sort()` o `sorted()`.
- **Búsqueda binaria por ID:** Permite ubicar registros por su ID entero sobre listas ordenadas por ID al cruzar datos entre módulos (por ejemplo, clientes, buses, viajes y pasajes).
- **Búsqueda secuencial:** Se usa cuando la consulta no es por ID ordenado, como buscar clientes por RUT o apellido (coincidencia exacta o parcial normalizada) o buses por patente.
- **Mapas y tramos:** Los diccionarios de posiciones y nombres de ciudades permiten validar el sentido del viaje, revisar si dos tramos `[pos_o, pos_d]` se superponen y calcular el porcentaje de tarifa según los segmentos usados.

## Pruebas realizadas
- Se probó el rechazo de RUT o patentes duplicadas, RUT con dígito verificador inválido y capacidades o asientos fuera de rango.
- Se verificó el cálculo de tarifas según tramos (100% Concepción–Santiago, 90% Chillán–Santiago, 60% Santiago–Rancagua) y el rechazo de tramos inválidos o con origen igual al destino.
- Se comprobó la reutilización del asiento 12 en tramos consecutivos sin choque (Concepción–Chillán, Chillán–Talca, Talca–Santiago) y el bloqueo cuando hay superposición.
- Se revisó la anulación de pasajes (liberando solo ese tramo, evitando anular dos veces y excluyendo anulados de la recaudación vigente), la emisión de nóminas ordenadas sin cambiar el CSV y la persistencia al reiniciar.
