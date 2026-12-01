# Utilidades visuales de consola con colorama
from colorama import Fore, Style, init

init(autoreset=True)


def titulo(texto: str) -> None:
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{'=' * 68}")
    print(f"{Fore.CYAN}{Style.BRIGHT}  {texto.upper()}")
    print(f"{Fore.CYAN}{Style.BRIGHT}{'=' * 68}")


def encabezado(texto: str) -> None:
    print(f"\n{Fore.YELLOW}{Style.BRIGHT}--- {texto} ---")


def exito(texto: str) -> None:
    print(f"{Fore.GREEN}[OK] {texto}")


def error(texto: str) -> None:
    print(f"{Fore.RED}{Style.BRIGHT}[ERROR] {texto}")


def advertencia(texto: str) -> None:
    print(f"{Fore.YELLOW}[AVISO] {texto}")


def pausar() -> None:
    input("\nPresiona ENTER para continuar...")


def mostrar_tabla(encabezados: list[str], filas: list[list[str]]) -> None:
    if len(filas) == 0:
        advertencia("No hay registros para mostrar.")
        return

    anchos: list[int] = []
    for e in encabezados:
        anchos.append(len(e))

    for fila in filas:
        for i in range(len(fila)):
            if len(fila[i]) > anchos[i]:
                anchos[i] = len(fila[i])

    linea_cab: str = ""
    for i in range(len(encabezados)):
        linea_cab = linea_cab + encabezados[i].ljust(anchos[i]) + " | "
    linea_cab = linea_cab[:-3]
    print(f"{Fore.YELLOW}{Style.BRIGHT}{linea_cab}")
    print(f"{Fore.YELLOW}{'-' * len(linea_cab)}")

    for fila in filas:
        linea: str = ""
        for i in range(len(fila)):
            celda: str = fila[i].ljust(anchos[i])
            if fila[i] == "vigente" or fila[i] == "disponible":
                celda = f"{Fore.GREEN}{celda}{Style.RESET_ALL}"
            elif fila[i] == "anulado" or fila[i] == "no disponible":
                celda = f"{Fore.RED}{celda}{Style.RESET_ALL}"
            linea = linea + celda + " | "
        print(linea[:-3])
    print(f"({len(filas)} registro(s))")
