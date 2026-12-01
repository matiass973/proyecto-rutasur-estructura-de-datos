# Gestión de clientes en archivo plano
import os
from algoritmos import buscar_objeto_por_id, busqueda_secuencial, ordenar_por_id
from cliente import Cliente
from config import ARCHIVO_CLIENTES, ENCODE
from validaciones import formatear_rut, validar_contacto, validar_nombre, validar_rut


def asegurar_archivo() -> None:
    if not os.path.exists("data"):
        os.makedirs("data")
    if not os.path.exists(ARCHIVO_CLIENTES):
        try:
            f = open(ARCHIVO_CLIENTES, "w", encoding=ENCODE)
            f.close()
        except OSError:
            pass


def listarTodos() -> list[Cliente]:
    asegurar_archivo()
    clientes_limpio: list[Cliente] = []
    try:
        f = open(ARCHIVO_CLIENTES, "r", encoding=ENCODE)
        lista: list[str] = f.readlines()
        f.close()
        for registro in lista:
            registro = registro.replace("\n", "").replace("\r", "").strip()
            if registro != "":
                datos: list[str] = registro.split(",")
                if len(datos) == 6:
                    try:
                        c = Cliente(int(datos[0]), datos[1], datos[2], datos[3], datos[4], datos[5])
                        clientes_limpio.append(c)
                    except ValueError:
                        pass
    except OSError:
        pass
    ordenar_por_id(clientes_limpio, "id_cliente")
    return clientes_limpio


def siguiente_id(lista: list[Cliente]) -> int:
    mayor: int = 0
    for c in lista:
        if c.id_cliente > mayor:
            mayor = c.id_cliente
    return mayor + 1


def guardar(rut: str, nombres: str, apellido_paterno: str, apellido_materno: str, contacto: str) -> tuple[bool, str]:
    rut = rut.strip()
    nombres = " ".join(nombres.split())
    apellido_paterno = " ".join(apellido_paterno.split())
    apellido_materno = " ".join(apellido_materno.split())
    contacto = contacto.strip()

    if rut == "" or nombres == "" or apellido_paterno == "" or apellido_materno == "" or contacto == "":
        return False, "Debes completar todos los campos."
    if not validar_rut(rut):
        return False, "El RUT ingresado no es válido; revisa el dígito verificador."
    if not validar_nombre(nombres) or not validar_nombre(apellido_paterno) or not validar_nombre(apellido_materno):
        return False, "Los nombres o apellidos tienen caracteres no permitidos."
    if not validar_contacto(contacto):
        return False, "Ingresa un correo electrónico o un número de teléfono válido."
    if "," in nombres or "," in apellido_paterno or "," in apellido_materno or "," in contacto:
        return False, "No puedes usar comas en los datos ingresados."

    lista: list[Cliente] = listarTodos()
    rut_formateado: str = formatear_rut(rut)
    if len(busqueda_secuencial(lista, "rut", rut_formateado, True)) > 0:
        return False, "Ya existe un cliente registrado con ese RUT."

    nuevo_id: int = siguiente_id(lista)
    try:
        f = open(ARCHIVO_CLIENTES, "a", encoding=ENCODE)
        f.write(f"{nuevo_id},{rut_formateado},{nombres},{apellido_paterno},{apellido_materno},{contacto}\n")
        f.close()
    except OSError:
        return False, "No se pudo guardar el cliente en el archivo."
    return True, f"Cliente guardado con el ID {nuevo_id}."


def buscarxId(id_cliente: int) -> Cliente | None:
    return buscar_objeto_por_id(listarTodos(), "id_cliente", id_cliente)


def buscarxRut(rut: str) -> Cliente | None:
    if rut.strip() == "":
        return None
    if not validar_rut(rut):
        return None
    coincidencias: list[Cliente] = busqueda_secuencial(listarTodos(), "rut", formatear_rut(rut), True)
    if len(coincidencias) > 0:
        return coincidencias[0]
    return None


def buscarxApellido(texto: str) -> list[Cliente]:
    lista: list[Cliente] = listarTodos()
    encontrados: list[Cliente] = busqueda_secuencial(lista, "apellido_paterno", texto, False)
    maternos: list[Cliente] = busqueda_secuencial(lista, "apellido_materno", texto, False)
    for c in maternos:
        ya_esta: bool = False
        for e in encontrados:
            if e.id_cliente == c.id_cliente:
                ya_esta = True
        if not ya_esta:
            encontrados.append(c)
    return encontrados
