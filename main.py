# Menú principal de consola
from algoritmos import buscar_objeto_por_id
from bus import Bus
import buses
from ciudad import Ciudad
import ciudades
from cliente import Cliente
import clientes
from nomina import ItemNomina
import nomina
import pasajes
import ui
from validaciones import convertir_entero
from viaje import Viaje
import viajes


def inicializar_archivos() -> None:
    ciudades.asegurar_archivo()
    clientes.asegurar_archivo()
    buses.asegurar_archivo()
    viajes.asegurar_archivo()
    pasajes.asegurar_archivo()


def tabla_ciudades() -> None:
    ui.encabezado("Ciudades (ID - Posición)")
    filas: list[list[str]] = []
    lista_ciudades: list[Ciudad] = ciudades.listarTodos()
    for c in lista_ciudades:
        filas.append([str(c.id_ciudad), c.nombre, str(c.posicion)])
    ui.mostrar_tabla(["ID", "Ciudad", "Posición"], filas)


def tabla_viajes() -> None:
    nombres: dict[int, str] = ciudades.mapa_nombres()
    lista_buses: list[Bus] = buses.listarTodos()
    filas: list[list[str]] = []
    for v in viajes.listarTodos():
        b: Bus | None = buscar_objeto_por_id(lista_buses, "id_bus", v.id_bus)
        patente: str = "?"
        if b is not None:
            patente = b.patente
        filas.append([
            str(v.id_viaje),
            v.fecha,
            v.hora,
            nombres.get(v.id_origen, "?"),
            nombres.get(v.id_destino, "?"),
            patente,
            f"${v.tarifa_base}",
        ])
    ui.mostrar_tabla(["ID", "Fecha", "Hora", "Origen", "Destino", "Patente", "Tarifa base"], filas)


def seleccionar_viaje() -> Viaje | None:
    ui.encabezado("Viajes programados")
    tabla_viajes()
    id_viaje: int | None = convertir_entero(input("ID del viaje: "))
    if id_viaje is None:
        ui.error("El ID del viaje debe ser un número entero.")
        return None
    v: Viaje | None = viajes.buscarxId(id_viaje)
    if v is None:
        ui.error("No existe un viaje con ese ID.")
    return v


def tabla_clientes_lista(lista: list[Cliente]) -> None:
    filas: list[list[str]] = []
    for c in lista:
        filas.append([
            str(c.id_cliente),
            c.rut,
            c.nombres,
            c.apellido_paterno,
            c.apellido_materno,
            c.contacto,
        ])
    ui.mostrar_tabla(["ID", "RUT", "Nombres", "Ap. paterno", "Ap. materno", "Contacto"], filas)


def tabla_buses_lista(lista: list[Bus]) -> None:
    filas: list[list[str]] = []
    for b in lista:
        filas.append([str(b.id_bus), b.patente, str(b.capacidad), b.estado])
    ui.mostrar_tabla(["ID", "Patente", "Capacidad", "Estado"], filas)


def menu_clientes() -> None:
    while True:
        ui.titulo("Clientes")
        print("  1. Registrar cliente")
        print("  2. Listar clientes")
        print("  3. Buscar por ID")
        print("  4. Buscar por RUT")
        print("  5. Buscar por apellido")
        print("  0. Volver")
        op: str = input("Opción: ").strip()

        if op == "0":
            return
        elif op == "1":
            ui.encabezado("Registrar cliente")
            ok: bool
            msg: str
            ok, msg = clientes.guardar(
                input("RUT (ej. 12345678-5): "),
                input("Nombres: "),
                input("Apellido paterno: "),
                input("Apellido materno: "),
                input("Contacto (correo o teléfono): "),
            )
            if ok:
                ui.exito(msg)
            else:
                ui.error(msg)
            ui.pausar()
        elif op == "2":
            ui.encabezado("Listado de clientes")
            tabla_clientes_lista(clientes.listarTodos())
            ui.pausar()
        elif op == "3":
            id_cli: int | None = convertir_entero(input("ID del cliente: "))
            if id_cli is None:
                ui.error("El ID debe ser un número entero.")
            else:
                cli: Cliente | None = clientes.buscarxId(id_cli)
                if cli is not None:
                    tabla_clientes_lista([cli])
                else:
                    tabla_clientes_lista([])
            ui.pausar()
        elif op == "4":
            cli_rut: Cliente | None = clientes.buscarxRut(input("RUT: "))
            if cli_rut is not None:
                tabla_clientes_lista([cli_rut])
            else:
                tabla_clientes_lista([])
            ui.pausar()
        elif op == "5":
            tabla_clientes_lista(clientes.buscarxApellido(input("Apellido (o parte del apellido): ")))
            ui.pausar()
        else:
            ui.error("Opción no válida.")


def menu_buses() -> None:
    while True:
        ui.titulo("Buses")
        print("  1. Registrar bus")
        print("  2. Listar buses")
        print("  3. Consultar bus")
        print("  4. Cambiar disponibilidad")
        print("  0. Volver")
        op: str = input("Opción: ").strip()

        if op == "0":
            return
        elif op == "1":
            ui.encabezado("Registrar bus")
            ok: bool
            msg: str
            ok, msg = buses.guardar(
                input("Patente (ej. BBCL12): "),
                input("Capacidad (asientos): "),
                input("Estado [disponible/no disponible] (ENTER = disponible): "),
            )
            if ok:
                ui.exito(msg)
            else:
                ui.error(msg)
            ui.pausar()
        elif op == "2":
            ui.encabezado("Listado de buses")
            tabla_buses_lista(buses.listarTodos())
            ui.pausar()
        elif op == "3":
            texto: str = input("ID o patente del bus: ").strip()
            id_bus: int | None = convertir_entero(texto)
            b: Bus | None = None
            if id_bus is not None:
                b = buses.buscarxId(id_bus)
            else:
                b = buses.buscarxPatente(texto)
            if b is not None:
                tabla_buses_lista([b])
            else:
                tabla_buses_lista([])
            ui.pausar()
        elif op == "4":
            id_bus_cambio: int | None = convertir_entero(input("ID del bus: "))
            if id_bus_cambio is None:
                ui.error("El ID debe ser un número entero.")
            else:
                ok_c: bool
                msg_c: str
                ok_c, msg_c = buses.cambiarEstado(id_bus_cambio, input("Nuevo estado [disponible/no disponible]: "))
                if ok_c:
                    ui.exito(msg_c)
                else:
                    ui.error(msg_c)
            ui.pausar()
        else:
            ui.error("Opción no válida.")


def menu_viajes() -> None:
    while True:
        ui.titulo("Viajes")
        print("  1. Programar viaje")
        print("  2. Listar / consultar viajes")
        print("  0. Volver")
        op: str = input("Opción: ").strip()

        if op == "0":
            return
        elif op == "1":
            ui.encabezado("Programar viaje")
            tabla_ciudades()
            ui.advertencia("Solo Concepción (1) <-> Santiago (6).")
            ui.encabezado("Buses")
            tabla_buses_lista(buses.listarTodos())
            ok: bool
            msg: str
            ok, msg = viajes.guardar(
                input("ID del bus: "),
                input("Fecha (AAAA-MM-DD): "),
                input("Hora (HH:MM): "),
                input("ID ciudad inicial: "),
                input("ID ciudad final: "),
                input("Tarifa base (ENTER = 10000): "),
            )
            if ok:
                ui.exito(msg)
            else:
                ui.error(msg)
            ui.pausar()
        elif op == "2":
            ui.encabezado("Viajes programados")
            tabla_viajes()
            ui.pausar()
        else:
            ui.error("Opción no válida.")


def menu_ventas() -> None:
    while True:
        ui.titulo("Ventas y anulaciones")
        print("  1. Vender pasaje")
        print("  2. Anular pasaje")
        print("  0. Volver")
        op: str = input("Opción: ").strip()

        if op == "0":
            return
        elif op == "1":
            ui.encabezado("Venta de pasaje")
            v: Viaje | None = seleccionar_viaje()
            if v is not None:
                print(viajes.describir_viaje(v))
                tabla_ciudades()
                ui.encabezado("Clientes")
                tabla_clientes_lista(clientes.listarTodos())
                ok: bool
                msg: str
                ok, msg = pasajes.vender(
                    input("ID del cliente: "),
                    str(v.id_viaje),
                    input("ID ciudad de origen del pasajero: "),
                    input("ID ciudad de destino del pasajero: "),
                    input("Número de asiento: "),
                )
                if ok:
                    ui.exito(msg)
                else:
                    ui.error(msg)
            ui.pausar()
        elif op == "2":
            ui.encabezado("Anular pasaje")
            v_anular: Viaje | None = seleccionar_viaje()
            if v_anular is not None:
                ui.encabezado("Pasajes del viaje")
                ui.mostrar_tabla(
                    ["ID", "Asiento", "Pasajero", "Origen", "Destino", "Valor", "Estado"],
                    pasajes.describir_pasajes(v_anular.id_viaje),
                )
                ok_a: bool
                msg_a: str
                ok_a, msg_a = pasajes.anular(input("ID del pasaje a anular: "))
                if ok_a:
                    ui.exito(msg_a)
                else:
                    ui.error(msg_a)
            ui.pausar()
        else:
            ui.error("Opción no válida.")


def accion_nomina() -> None:
    ui.encabezado("Nómina de pasajeros")
    v: Viaje | None = seleccionar_viaje()
    if v is None:
        ui.pausar()
        return
    for clave in nomina.CRITERIOS:
        print(f"  {clave}. {nomina.CRITERIOS[clave]}")
    criterio: str = input("Ordenar por: ").strip()
    if criterio not in nomina.CRITERIOS:
        ui.error("Criterio no válido.")
        ui.pausar()
        return
    lista: list[ItemNomina] = nomina.obtener_nomina_ordenada(v.id_viaje, criterio)
    ui.encabezado(f"NÓMINA - {viajes.describir_viaje(v)}")
    filas: list[list[str]] = []
    for item in lista:
        filas.append([
            str(item.asiento),
            item.apellido_paterno,
            item.apellido_materno,
            item.nombres,
            item.embarque,
            item.destino_final,
        ])
    ui.mostrar_tabla(["Asiento", "Ap. paterno", "Ap. materno", "Nombres", "Embarca en", "Destino final"], filas)
    ui.pausar()


def menu_reportes() -> None:
    while True:
        ui.titulo("Consultas y reportes")
        print("  1. Listado de clientes")
        print("  2. Listado de buses")
        print("  3. Viajes programados")
        print("  4. Pasajes vigentes y anulados de un viaje")
        print("  5. Recaudación vigente de un viaje")
        print("  6. Ocupación / disponibilidad por tramo")
        print("  0. Volver")
        op: str = input("Opción: ").strip()

        if op == "0":
            return
        elif op == "1":
            ui.encabezado("Listado de clientes")
            tabla_clientes_lista(clientes.listarTodos())
            ui.pausar()
        elif op == "2":
            ui.encabezado("Listado de buses")
            tabla_buses_lista(buses.listarTodos())
            ui.pausar()
        elif op == "3":
            ui.encabezado("Viajes programados")
            tabla_viajes()
            ui.pausar()
        elif op == "4":
            v_rep: Viaje | None = seleccionar_viaje()
            if v_rep is not None:
                ui.encabezado(f"PASAJES - {viajes.describir_viaje(v_rep)}")
                ui.mostrar_tabla(
                    ["ID", "Asiento", "Pasajero", "Origen", "Destino", "Valor", "Estado"],
                    pasajes.describir_pasajes(v_rep.id_viaje),
                )
            ui.pausar()
        elif op == "5":
            v_rec: Viaje | None = seleccionar_viaje()
            if v_rec is not None:
                total: int = pasajes.recaudacion_vigente(v_rec.id_viaje)
                ui.encabezado(f"RECAUDACIÓN VIGENTE - {viajes.describir_viaje(v_rec)}")
                ui.exito(f"Total recaudado (sin contar anulados): ${total}")
            ui.pausar()
        elif op == "6":
            v_oc: Viaje | None = seleccionar_viaje()
            if v_oc is not None:
                tabla_ciudades()
                id_o: int | None = convertir_entero(input("ID ciudad de origen del tramo: "))
                id_d: int | None = convertir_entero(input("ID ciudad de destino del tramo: "))
                if id_o is None or id_d is None:
                    ui.error("El origen y el destino deben ser números enteros.")
                else:
                    motivo: str = pasajes.validar_tramo(v_oc, id_o, id_d)
                    if motivo != "":
                        ui.error(motivo)
                    else:
                        b: Bus | None = buses.buscarxId(v_oc.id_bus)
                        cap: int = b.capacidad if b is not None else 0
                        ocupados: list[int]
                        libres: list[int]
                        ocupados, libres = pasajes.calcular_ocupacion(v_oc.id_viaje, id_o, id_d, cap)
                        nombres: dict[int, str] = ciudades.mapa_nombres()
                        ui.encabezado(f"OCUPACIÓN {nombres.get(id_o, '?')} -> {nombres.get(id_d, '?')}")
                        ui.advertencia(f"Ocupados ({len(ocupados)}): {ocupados}")
                        ui.exito(f"Libres ({len(libres)}): {libres}")
            ui.pausar()
        else:
            ui.error("Opción no válida.")


def main() -> None:
    inicializar_archivos()
    while True:
        ui.titulo("RutaSur Transportes - Menú Principal")
        print("  1. Clientes")
        print("  2. Buses")
        print("  3. Ciudades")
        print("  4. Viajes")
        print("  5. Ventas y anulaciones")
        print("  6. Nómina de pasajeros")
        print("  7. Consultas y reportes")
        print("  0. Salir")
        op: str = input("Opción: ").strip()

        if op == "0":
            ui.exito("Hasta pronto. Los datos quedaron guardados.")
            break
        elif op == "1":
            menu_clientes()
        elif op == "2":
            menu_buses()
        elif op == "3":
            tabla_ciudades()
            ui.pausar()
        elif op == "4":
            menu_viajes()
        elif op == "5":
            menu_ventas()
        elif op == "6":
            accion_nomina()
        elif op == "7":
            menu_reportes()
        else:
            ui.error("Opción no válida.")


if __name__ == "__main__":
    main()
