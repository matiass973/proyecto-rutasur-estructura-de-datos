# Algoritmos de ordenamiento y búsqueda sobre listas de objetos
from typing import Any
from validaciones import normalizar_texto


def ordenar_por_id(lista: list[Any], nombre_atributo: str) -> None:
    total: int = len(lista)
    for pasada in range(total - 1):
        hubo_intercambio: bool = False
        for j in range(total - 1 - pasada):
            if getattr(lista[j], nombre_atributo) > getattr(lista[j + 1], nombre_atributo):
                aux: Any = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = aux
                hubo_intercambio = True
        if not hubo_intercambio:
            break


def busqueda_binaria_id(lista: list[Any], nombre_atributo: str, objetivo: int) -> int:
    inicio: int = 0
    fin: int = len(lista) - 1
    while inicio <= fin:
        medio: int = (inicio + fin) // 2
        valor: int = getattr(lista[medio], nombre_atributo)
        if valor == objetivo:
            return medio
        elif valor < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1


def buscar_objeto_por_id(lista: list[Any], nombre_atributo: str, objetivo: int) -> Any:
    indice: int = busqueda_binaria_id(lista, nombre_atributo, objetivo)
    if indice >= 0:
        return lista[indice]
    return None


def busqueda_secuencial(lista: list[Any], nombre_atributo: str, valor: str, exacta: bool = True) -> list[Any]:
    objetivo: str = normalizar_texto(valor)
    encontrados: list[Any] = []
    for item in lista:
        actual: str = normalizar_texto(str(getattr(item, nombre_atributo)))
        if exacta:
            if actual == objetivo:
                encontrados.append(item)
        else:
            if objetivo in actual:
                encontrados.append(item)
    return encontrados
