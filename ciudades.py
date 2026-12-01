# Gestión de ciudades del corredor y sus posiciones
import os
from algoritmos import buscar_objeto_por_id, ordenar_por_id
from ciudad import Ciudad
from config import ARCHIVO_CIUDADES, ENCODE


def asegurar_archivo() -> None:
    if not os.path.exists("data"):
        os.makedirs("data")
    if not os.path.exists(ARCHIVO_CIUDADES) or os.path.getsize(ARCHIVO_CIUDADES) == 0:
        try:
            f = open(ARCHIVO_CIUDADES, "w", encoding=ENCODE)
            f.write("1,Concepción,0\n")
            f.write("2,Chillán,1\n")
            f.write("3,Linares,2\n")
            f.write("4,Talca,3\n")
            f.write("5,Rancagua,4\n")
            f.write("6,Santiago,5\n")
            f.close()
        except OSError:
            pass


def listarTodos() -> list[Ciudad]:
    asegurar_archivo()
    ciudades_limpio: list[Ciudad] = []
    try:
        f = open(ARCHIVO_CIUDADES, "r", encoding=ENCODE)
        lista: list[str] = f.readlines()
        f.close()
        for registro in lista:
            registro = registro.replace("\n", "").replace("\r", "").strip()
            if registro != "":
                datos: list[str] = registro.split(",")
                if len(datos) == 3:
                    try:
                        c = Ciudad(int(datos[0]), datos[1], int(datos[2]))
                        ciudades_limpio.append(c)
                    except ValueError:
                        pass
    except OSError:
        pass
    ordenar_por_id(ciudades_limpio, "id_ciudad")
    return ciudades_limpio


def buscarxId(id_ciudad: int) -> Ciudad | None:
    return buscar_objeto_por_id(listarTodos(), "id_ciudad", id_ciudad)


def mapa_posiciones() -> dict[int, int]:
    posiciones: dict[int, int] = {}
    for c in listarTodos():
        posiciones[c.id_ciudad] = c.posicion
    return posiciones


def mapa_nombres() -> dict[int, str]:
    nombres: dict[int, str] = {}
    for c in listarTodos():
        nombres[c.id_ciudad] = c.nombre
    return nombres
