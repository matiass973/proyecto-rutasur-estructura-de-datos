# Gestión de buses en archivo plano
import os
from algoritmos import buscar_objeto_por_id, busqueda_secuencial, ordenar_por_id
from bus import Bus
from config import ARCHIVO_BUSES, ENCODE
from validaciones import convertir_entero, normalizar_patente, validar_patente

CAPACIDAD_MAXIMA: int = 100


def asegurar_archivo() -> None:
    if not os.path.exists("data"):
        os.makedirs("data")
    if not os.path.exists(ARCHIVO_BUSES):
        try:
            f = open(ARCHIVO_BUSES, "w", encoding=ENCODE)
            f.close()
        except OSError:
            pass


def listarTodos() -> list[Bus]:
    asegurar_archivo()
    buses_limpio: list[Bus] = []
    try:
        f = open(ARCHIVO_BUSES, "r", encoding=ENCODE)
        lista: list[str] = f.readlines()
        f.close()
        for registro in lista:
            registro = registro.replace("\n", "").replace("\r", "").strip()
            if registro != "":
                datos: list[str] = registro.split(",")
                if len(datos) == 4:
                    try:
                        b = Bus(int(datos[0]), datos[1], int(datos[2]), datos[3])
                        buses_limpio.append(b)
                    except ValueError:
                        pass
    except OSError:
        pass
    ordenar_por_id(buses_limpio, "id_bus")
    return buses_limpio


def siguiente_id(lista: list[Bus]) -> int:
    mayor: int = 0
    for b in lista:
        if b.id_bus > mayor:
            mayor = b.id_bus
    return mayor + 1


def guardar(patente: str, capacidad_texto: str, estado: str = "disponible") -> tuple[bool, str]:
    patente = normalizar_patente(patente)
    estado = estado.strip().lower()
    if estado == "":
        estado = "disponible"

    if patente == "":
        return False, "Debes ingresar una patente."
    if not validar_patente(patente):
        return False, "Patente no válida (usa formato LLLL99 o LL9999)."

    capacidad: int | None = convertir_entero(capacidad_texto)
    if capacidad is None or capacidad <= 0:
        return False, "La capacidad debe ser un número entero mayor que cero."
    if capacidad > CAPACIDAD_MAXIMA:
        return False, f"La capacidad máxima permitida es de {CAPACIDAD_MAXIMA} asientos."
    if estado != "disponible" and estado != "no disponible":
        return False, "Estado no válido: escribe 'disponible' o 'no disponible'."

    lista: list[Bus] = listarTodos()
    if len(busqueda_secuencial(lista, "patente", patente, True)) > 0:
        return False, "Ya existe un bus registrado con esa patente."

    nuevo_id: int = siguiente_id(lista)
    try:
        f = open(ARCHIVO_BUSES, "a", encoding=ENCODE)
        f.write(f"{nuevo_id},{patente},{capacidad},{estado}\n")
        f.close()
    except OSError:
        return False, "No se pudo guardar el bus en el archivo."
    return True, f"Bus guardado con el ID {nuevo_id}."


def buscarxId(id_bus: int) -> Bus | None:
    return buscar_objeto_por_id(listarTodos(), "id_bus", id_bus)


def buscarxPatente(patente: str) -> Bus | None:
    coincidencias: list[Bus] = busqueda_secuencial(listarTodos(), "patente", normalizar_patente(patente), True)
    if len(coincidencias) > 0:
        return coincidencias[0]
    return None


def cambiarEstado(id_bus: int, nuevo_estado: str) -> tuple[bool, str]:
    nuevo_estado = nuevo_estado.strip().lower()
    if nuevo_estado != "disponible" and nuevo_estado != "no disponible":
        return False, "Estado no válido: escribe 'disponible' o 'no disponible'."
    lista: list[Bus] = listarTodos()
    bus_buscado: Bus | None = buscar_objeto_por_id(lista, "id_bus", id_bus)
    if bus_buscado is None:
        return False, "No se encontró un bus con ese ID."

    for b in lista:
        if b.id_bus == bus_buscado.id_bus:
            b.estado = nuevo_estado

    try:
        f = open(ARCHIVO_BUSES, "w", encoding=ENCODE)
        for b in lista:
            f.write(f"{b.id_bus},{b.patente},{b.capacidad},{b.estado}\n")
        f.close()
    except OSError:
        return False, "No se pudo actualizar el archivo de buses."
    return True, f"El bus {id_bus} ahora figura como '{nuevo_estado}'."
