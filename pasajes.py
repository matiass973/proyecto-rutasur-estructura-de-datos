# Venta, anulación y ocupación de asientos por tramo
import os
from algoritmos import buscar_objeto_por_id, ordenar_por_id
from bus import Bus
import buses
import ciudades
from cliente import Cliente
import clientes
from config import ARCHIVO_PASAJES, ENCODE
from pasaje import Pasaje
from tarifas import calcular_tarifa
from validaciones import convertir_entero
from viaje import Viaje
import viajes

VIGENTE: str = "vigente"
ANULADO: str = "anulado"


def asegurar_archivo() -> None:
    if not os.path.exists("data"):
        os.makedirs("data")
    if not os.path.exists(ARCHIVO_PASAJES):
        try:
            f = open(ARCHIVO_PASAJES, "w", encoding=ENCODE)
            f.close()
        except OSError:
            pass


def listarTodos() -> list[Pasaje]:
    asegurar_archivo()
    pasajes_limpio: list[Pasaje] = []
    try:
        f = open(ARCHIVO_PASAJES, "r", encoding=ENCODE)
        lista: list[str] = f.readlines()
        f.close()
        for registro in lista:
            registro = registro.replace("\n", "").replace("\r", "").strip()
            if registro != "":
                datos: list[str] = registro.split(",")
                if len(datos) == 8:
                    try:
                        p = Pasaje(
                            int(datos[0]),
                            int(datos[1]),
                            int(datos[2]),
                            int(datos[3]),
                            int(datos[4]),
                            int(datos[5]),
                            int(datos[6]),
                            datos[7],
                        )
                        pasajes_limpio.append(p)
                    except ValueError:
                        pass
    except OSError:
        pass
    ordenar_por_id(pasajes_limpio, "id_pasaje")
    return pasajes_limpio


def siguiente_id(lista: list[Pasaje]) -> int:
    mayor: int = 0
    for p in lista:
        if p.id_pasaje > mayor:
            mayor = p.id_pasaje
    return mayor + 1


def calcular_tramo(pos_origen: int, pos_destino: int) -> list[int]:
    if pos_origen < pos_destino:
        return [pos_origen, pos_destino]
    return [pos_destino, pos_origen]


def tramos_se_superponen(a: list[int], b: list[int]) -> bool:
    return a[0] < b[1] and b[0] < a[1]


def validar_tramo(v: Viaje, id_origen: int, id_destino: int) -> str:
    posiciones: dict[int, int] = ciudades.mapa_posiciones()
    if id_origen not in posiciones or id_destino not in posiciones:
        return "La ciudad de origen o de destino no existe."
    if id_origen == id_destino:
        return "El origen y el destino no pueden ser la misma ciudad."
    pos_o: int = posiciones[id_origen]
    pos_d: int = posiciones[id_destino]
    if viajes.sentido_viaje(v) * (pos_d - pos_o) <= 0:
        return "El tramo no respeta el sentido del viaje."
    return ""


def pasajes_de_viaje(id_viaje: int, estado: str = "") -> list[Pasaje]:
    resultado: list[Pasaje] = []
    for p in listarTodos():
        if p.id_viaje == id_viaje:
            if estado == "" or p.estado == estado:
                resultado.append(p)
    return resultado


def asientos_ocupados_en_tramo(id_viaje: int, tramo: list[int]) -> list[int]:
    posiciones: dict[int, int] = ciudades.mapa_posiciones()
    ocupados: list[int] = []
    for p in pasajes_de_viaje(id_viaje, VIGENTE):
        if p.id_origen in posiciones and p.id_destino in posiciones:
            tramo_pasaje: list[int] = calcular_tramo(posiciones[p.id_origen], posiciones[p.id_destino])
            if tramos_se_superponen(tramo_pasaje, tramo):
                if p.asiento not in ocupados:
                    ocupados.append(p.asiento)
    return ocupados


def vender(id_cliente_texto: str, id_viaje_texto: str, id_origen_texto: str, id_destino_texto: str, asiento_texto: str) -> tuple[bool, str]:
    id_cliente: int | None = convertir_entero(id_cliente_texto)
    id_viaje: int | None = convertir_entero(id_viaje_texto)
    id_origen: int | None = convertir_entero(id_origen_texto)
    id_destino: int | None = convertir_entero(id_destino_texto)
    asiento: int | None = convertir_entero(asiento_texto)
    if id_cliente is None or id_viaje is None or id_origen is None or id_destino is None or asiento is None:
        return False, "El cliente, viaje, origen, destino y asiento deben ser números enteros."

    if clientes.buscarxId(id_cliente) is None:
        return False, "No existe un cliente con ese ID."
    v: Viaje | None = viajes.buscarxId(id_viaje)
    if v is None:
        return False, "No existe un viaje con ese ID."
    b: Bus | None = buses.buscarxId(v.id_bus)
    if b is None:
        return False, "No se encontró el bus asignado a este viaje."

    motivo: str = validar_tramo(v, id_origen, id_destino)
    if motivo != "":
        return False, motivo

    if asiento < 1 or asiento > b.capacidad:
        return False, f"Número de asiento no válido: debe estar entre 1 y {b.capacidad}."

    posiciones: dict[int, int] = ciudades.mapa_posiciones()
    pos_o: int = posiciones[id_origen]
    pos_d: int = posiciones[id_destino]
    tramo: list[int] = calcular_tramo(pos_o, pos_d)
    if asiento in asientos_ocupados_en_tramo(id_viaje, tramo):
        return False, f"El asiento {asiento} ya está ocupado en un tramo que se superpone."

    valor: int = calcular_tarifa(v.tarifa_base, pos_o, pos_d)
    lista: list[Pasaje] = listarTodos()
    nuevo_id: int = siguiente_id(lista)

    try:
        f = open(ARCHIVO_PASAJES, "a", encoding=ENCODE)
        f.write(f"{nuevo_id},{id_viaje},{id_cliente},{id_origen},{id_destino},{asiento},{valor},{VIGENTE}\n")
        f.close()
    except OSError:
        return False, "No se pudo guardar el pasaje en el archivo."
    return True, f"Pasaje {nuevo_id} vendido. Asiento {asiento}, valor: ${valor}."


def anular(id_pasaje_texto: str) -> tuple[bool, str]:
    id_pasaje: int | None = convertir_entero(id_pasaje_texto)
    if id_pasaje is None:
        return False, "El ID del pasaje debe ser un número entero."
    lista: list[Pasaje] = listarTodos()
    pasaje_buscado: Pasaje | None = buscar_objeto_por_id(lista, "id_pasaje", id_pasaje)
    if pasaje_buscado is None:
        return False, "No se encontró un pasaje con ese ID."
    if pasaje_buscado.estado == ANULADO:
        return False, "Ese pasaje ya estaba anulado."

    for p in lista:
        if p.id_pasaje == pasaje_buscado.id_pasaje:
            p.estado = ANULADO

    try:
        f = open(ARCHIVO_PASAJES, "w", encoding=ENCODE)
        for p in lista:
            f.write(f"{p.id_pasaje},{p.id_viaje},{p.id_cliente},{p.id_origen},{p.id_destino},{p.asiento},{p.valor},{p.estado}\n")
        f.close()
    except OSError:
        return False, "No se pudo actualizar el archivo de pasajes."
    return True, f"Pasaje {id_pasaje} anulado; el asiento {pasaje_buscado.asiento} quedó disponible en su tramo."


def recaudacion_vigente(id_viaje: int) -> int:
    total: int = 0
    for p in pasajes_de_viaje(id_viaje, VIGENTE):
        total = total + p.valor
    return total


def calcular_ocupacion(id_viaje: int, id_origen: int, id_destino: int, capacidad: int) -> tuple[list[int], list[int]]:
    posiciones: dict[int, int] = ciudades.mapa_posiciones()
    if id_origen not in posiciones or id_destino not in posiciones:
        return [], []
    tramo: list[int] = calcular_tramo(posiciones[id_origen], posiciones[id_destino])
    ocupados: list[int] = asientos_ocupados_en_tramo(id_viaje, tramo)
    for i in range(len(ocupados) - 1):
        for j in range(len(ocupados) - 1 - i):
            if ocupados[j] > ocupados[j + 1]:
                aux: int = ocupados[j]
                ocupados[j] = ocupados[j + 1]
                ocupados[j + 1] = aux
    libres: list[int] = []
    for a in range(1, capacidad + 1):
        if a not in ocupados:
            libres.append(a)
    return ocupados, libres


def describir_pasajes(id_viaje: int, estado: str = "") -> list[list[str]]:
    nombres: dict[int, str] = ciudades.mapa_nombres()
    lista_clientes: list[Cliente] = clientes.listarTodos()
    filas: list[list[str]] = []
    for p in pasajes_de_viaje(id_viaje, estado):
        cli: Cliente | None = buscar_objeto_por_id(lista_clientes, "id_cliente", p.id_cliente)
        nombre_cli: str = "(cliente no encontrado)"
        if cli is not None:
            nombre_cli = cli.nombre_completo()
        filas.append([
            str(p.id_pasaje),
            str(p.asiento),
            nombre_cli,
            nombres.get(p.id_origen, "?"),
            nombres.get(p.id_destino, "?"),
            f"${p.valor}",
            p.estado,
        ])
    return filas
