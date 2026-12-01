# Funciones auxiliares para limpiar texto, convertir números y validar datos


def normalizar_texto(texto: str) -> str:
    texto = texto.strip().lower()
    reemplazos: dict[str, str] = {
        "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u"
    }
    resultado: str = ""
    for letra in texto:
        if letra in reemplazos:
            resultado = resultado + reemplazos[letra]
        else:
            resultado = resultado + letra
    return " ".join(resultado.split())


def convertir_entero(texto: str) -> int | None:
    try:
        return int(texto.strip())
    except ValueError:
        return None


def limpiar_rut(rut: str) -> str:
    return rut.replace(".", "").replace("-", "").replace(" ", "").upper()


def calcular_dv(cuerpo: str) -> str:
    suma: int = 0
    factor: int = 2
    for i in range(len(cuerpo) - 1, -1, -1):
        suma = suma + int(cuerpo[i]) * factor
        if factor == 7:
            factor = 2
        else:
            factor = factor + 1
    resto: int = 11 - (suma % 11)
    if resto == 11:
        return "0"
    elif resto == 10:
        return "K"
    else:
        return str(resto)


def validar_rut(rut: str) -> bool:
    limpio: str = limpiar_rut(rut)
    if len(limpio) < 8 or len(limpio) > 9:
        return False
    cuerpo: str = limpio[:-1]
    dv: str = limpio[-1]
    if not cuerpo.isdigit():
        return False
    return calcular_dv(cuerpo) == dv


def formatear_rut(rut: str) -> str:
    limpio: str = limpiar_rut(rut)
    return f"{limpio[:-1]}-{limpio[-1]}"


def validar_nombre(texto: str) -> bool:
    texto = texto.strip()
    if texto == "":
        return False
    permitidos: str = "abcdefghijklmnñopqrstuvwxyzáéíóúü '-"
    for letra in texto.lower():
        if letra not in permitidos:
            return False
    return True


def validar_contacto(texto: str) -> bool:
    texto = texto.strip()
    if "@" in texto and "." in texto and len(texto) >= 5:
        return True
    limpio: str = texto.replace("+", "").replace(" ", "")
    if limpio.isdigit() and len(limpio) >= 8:
        return True
    return False


def normalizar_patente(patente: str) -> str:
    return patente.replace("-", "").replace(" ", "").upper()


def validar_patente(patente: str) -> bool:
    p: str = normalizar_patente(patente)
    if len(p) != 6:
        return False
    if p[:4].isalpha() and p[4:].isdigit():
        return True
    if p[:2].isalpha() and p[2:].isdigit():
        return True
    return False


def dias_del_mes(anio: int, mes: int) -> int:
    if mes == 2:
        es_bisiesto: bool = (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)
        if es_bisiesto:
            return 29
        return 28
    if mes in (4, 6, 9, 11):
        return 30
    return 31


def validar_fecha(texto: str) -> bool:
    partes: list[str] = texto.strip().split("-")
    if len(partes) != 3:
        return False
    if len(partes[0]) != 4 or len(partes[1]) != 2 or len(partes[2]) != 2:
        return False
    if not (partes[0].isdigit() and partes[1].isdigit() and partes[2].isdigit()):
        return False
    anio: int = int(partes[0])
    mes: int = int(partes[1])
    dia: int = int(partes[2])
    if anio < 1900 or mes < 1 or mes > 12:
        return False
    max_dias: int = dias_del_mes(anio, mes)
    if dia < 1 or dia > max_dias:
        return False
    return True


def validar_hora(texto: str) -> bool:
    partes: list[str] = texto.strip().split(":")
    if len(partes) != 2:
        return False
    if len(partes[0]) != 2 or len(partes[1]) != 2:
        return False
    if not (partes[0].isdigit() and partes[1].isdigit()):
        return False
    hora: int = int(partes[0])
    minuto: int = int(partes[1])
    if hora < 0 or hora > 23 or minuto < 0 or minuto > 59:
        return False
    return True
