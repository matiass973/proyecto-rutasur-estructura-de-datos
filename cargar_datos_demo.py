# Carga inicial de datos de prueba en data/
import buses
import ciudades
import clientes
from config import ARCHIVO_BUSES, ARCHIVO_CLIENTES, ARCHIVO_PASAJES, ARCHIVO_VIAJES, ENCODE
import pasajes
from validaciones import calcular_dv
import viajes


def rut_con_dv(cuerpo: str) -> str:
    return f"{cuerpo}-{calcular_dv(cuerpo)}"


def cargar() -> None:
    ciudades.asegurar_archivo()
    for ruta in [ARCHIVO_CLIENTES, ARCHIVO_BUSES, ARCHIVO_VIAJES, ARCHIVO_PASAJES]:
        try:
            f = open(ruta, "w", encoding=ENCODE)
            f.close()
        except OSError:
            pass

    clientes.guardar(rut_con_dv("12345678"), "Juan Carlos", "Pérez", "González", "juan.perez@correo.cl")
    clientes.guardar(rut_con_dv("15876432"), "María José", "Muñoz", "Araya", "+56912345678")
    clientes.guardar(rut_con_dv("18234567"), "Pedro Antonio", "Soto", "Fuentes", "pedro.soto@correo.cl")
    clientes.guardar(rut_con_dv("9876543"), "Ana", "Pérez", "Álvarez", "ana.perez@correo.cl")
    clientes.guardar(rut_con_dv("20123456"), "Felipe", "Contreras", "Díaz", "+56987654321")
    clientes.guardar(rut_con_dv("16543210"), "Valentina", "Araya", "Muñoz", "vale.araya@correo.cl")

    buses.guardar("BBCL12", "40")
    buses.guardar("KRTW45", "30")
    buses.guardar("DFGH78", "20", "no disponible")

    viajes.guardar("1", "2026-12-01", "08:00", "1", "6", "10000")
    viajes.guardar("2", "2026-12-01", "15:30", "6", "1", "12000")

    pasajes.vender("1", "1", "1", "2", "12")
    pasajes.vender("2", "1", "2", "4", "12")
    pasajes.vender("3", "1", "4", "6", "12")
    pasajes.vender("4", "1", "1", "6", "5")
    pasajes.vender("5", "1", "2", "6", "7")
    pasajes.vender("6", "1", "3", "5", "20")
    pasajes.anular("6")
    pasajes.vender("1", "1", "3", "5", "20")


if __name__ == "__main__":
    cargar()
    print("Datos de prueba cargados correctamente en data/.")
