# Programación y consulta de viajes en archivo plano
import os
from algoritmos import buscar_objeto_por_id, ordenar_por_id
from bus import Bus
import buses
import ciudades
from config import ARCHIVO_VIAJES, ENCODE, TARIFA_BASE_DEFAULT
from validaciones import convertir_entero, validar_fecha, validar_hora
from viaje import Viaje


def asegurar_archivo() -> None:
    if not os.path.exists("data"):
        os.makedirs("data")
    if not os.path.exists(ARCHIVO_VIAJES):
        try:
            f = open(ARCHIVO_VIAJES, "w", encoding=ENCODE)
            f.close()
        except OSError:
            pass


def listarTodos() -> list[Viaje]:
    asegurar_archivo()
    viajes_limpio: list[Viaje] = []
    try:
        f = open(ARCHIVO_VIAJES, "r", encoding=ENCODE)
        lista: list[str] = f.readlines()
        f.close()
        for registro in lista:
            registro = registro.replace("\n", "").replace("\r", "").strip()
            if registro != "":
                datos: list[str] = registro.split(",")
                if len(datos) == 7:
                    try:
                        v = Viaje(
                            int(datos[0]),
                            int(datos[1]),
                            datos[2],
                            datos[3],
                            int(datos[4]),
                            int(datos[5]),
                            int(datos[6]),
                        )
                        viajes_limpio.append(v)
                    except ValueError:
                        pass
    except OSError:
        pass
    ordenar_por_id(viajes_limpio, "id_viaje")
    return viajes_limpio


def siguiente_id(lista: list[Viaje]) -> int:
    mayor: int = 0
    for v in lista:
        if v.id_viaje > mayor:
            mayor = v.id_viaje
    return mayor + 1


def buscarxId(id_viaje: int) -> Viaje | None:
    return buscar_objeto_por_id(listarTodos(), "id_viaje", id_viaje)


def sentido_viaje(v: Viaje) -> int:
    posiciones: dict[int, int] = ciudades.mapa_posiciones()
    if posiciones.get(v.id_origen, -1) == 0:
        return 1
    return -1


def guardar(id_bus_texto: str, fecha: str, hora: str, id_origen_texto: str, id_destino_texto: str, tarifa_texto: str) -> tuple[bool, str]:
    id_bus: int | None = convertir_entero(id_bus_texto)
    id_origen: int | None = convertir_entero(id_origen_texto)
    id_destino: int | None = convertir_entero(id_destino_texto)
    tarifa_texto = tarifa_texto.strip()
    if tarifa_texto == "":
        tarifa_texto = str(TARIFA_BASE_DEFAULT)
    tarifa: int | None = convertir_entero(tarifa_texto)
    fecha = fecha.strip()
    hora = hora.strip()

    if id_bus is None:
        return False, "El ID del bus debe ser un número entero."
    bus_encontrado: Bus | None = buses.buscarxId(id_bus)
    if bus_encontrado is None:
        return False, "El bus indicado no existe."
    if bus_encontrado.estado != "disponible":
        return False, "El bus seleccionado no está disponible."
    if not validar_fecha(fecha):
        return False, "Fecha no válida (usa el formato AAAA-MM-DD)."
    if not validar_hora(hora):
        return False, "Hora no válida (usa el formato HH:MM en 24 horas)."
    if id_origen is None or id_destino is None:
        return False, "El origen y el destino deben ser IDs numéricos de ciudad."

    posiciones: dict[int, int] = ciudades.mapa_posiciones()
    if id_origen not in posiciones or id_destino not in posiciones:
        return False, "La ciudad de origen o de destino no existe."
    pos_o: int = posiciones[id_origen]
    pos_d: int = posiciones[id_destino]
    if not ((pos_o == 0 and pos_d == 5) or (pos_o == 5 and pos_d == 0)):
        return False, "Solo se pueden programar viajes de Concepción a Santiago o de Santiago a Concepción."
    if tarifa is None or tarifa <= 0:
        return False, "La tarifa base debe ser un número entero mayor que cero."

    lista: list[Viaje] = listarTodos()
    for v in lista:
        if v.id_bus == id_bus and v.fecha == fecha and v.hora == hora:
            return False, "Ese bus ya tiene otro viaje asignado en esa fecha y hora."

    nuevo_id: int = siguiente_id(lista)
    try:
        f = open(ARCHIVO_VIAJES, "a", encoding=ENCODE)
        f.write(f"{nuevo_id},{id_bus},{fecha},{hora},{id_origen},{id_destino},{tarifa}\n")
        f.close()
    except OSError:
        return False, "No se pudo guardar el viaje en el archivo."
    return True, f"Viaje programado con el ID {nuevo_id}."


def describir_viaje(v: Viaje) -> str:
    nombres: dict[int, str] = ciudades.mapa_nombres()
    return f"Viaje {v.id_viaje} | {v.fecha} {v.hora} | {nombres.get(v.id_origen, '?')} -> {nombres.get(v.id_destino, '?')}"
