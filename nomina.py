# Construcción y ordenamiento de nóminas de pasajeros
from algoritmos import buscar_objeto_por_id
import ciudades
from cliente import Cliente
import clientes
from pasaje import Pasaje
import pasajes
from validaciones import normalizar_texto
from viaje import Viaje
import viajes

CRITERIOS: dict[str, str] = {
    "1": "Apellido paterno (A-Z)",
    "2": "Nombres (A-Z)",
    "3": "Número de asiento",
}


class ItemNomina:
    def __init__(self, asiento: int, apellido_paterno: str, apellido_materno: str, nombres: str, embarque: str, destino_final: str, orden_embarque: int) -> None:
        self.asiento: int = asiento
        self.apellido_paterno: str = apellido_paterno
        self.apellido_materno: str = apellido_materno
        self.nombres: str = nombres
        self.embarque: str = embarque
        self.destino_final: str = destino_final
        self.orden_embarque: int = orden_embarque


def construir_nomina(id_viaje: int) -> list[ItemNomina]:
    v: Viaje | None = viajes.buscarxId(id_viaje)
    if v is None:
        return []
    sentido: int = viajes.sentido_viaje(v)
    posiciones: dict[int, int] = ciudades.mapa_posiciones()
    nombres: dict[int, str] = ciudades.mapa_nombres()
    lista_clientes: list[Cliente] = clientes.listarTodos()

    nomina: list[ItemNomina] = []
    pasajes_vigentes: list[Pasaje] = pasajes.pasajes_de_viaje(id_viaje, pasajes.VIGENTE)
    for p in pasajes_vigentes:
        if p.id_origen in posiciones and p.id_destino in posiciones:
            cli: Cliente | None = buscar_objeto_por_id(lista_clientes, "id_cliente", p.id_cliente)
            pos_o: int = posiciones[p.id_origen]
            orden_emb: int = pos_o if sentido == 1 else (5 - pos_o)

            ap_pat: str = "(no encontrado)"
            ap_mat: str = ""
            nom: str = ""
            if cli is not None:
                ap_pat = cli.apellido_paterno
                ap_mat = cli.apellido_materno
                nom = cli.nombres

            nomina.append(ItemNomina(
                p.asiento,
                ap_pat,
                ap_mat,
                nom,
                nombres.get(p.id_origen, "?"),
                nombres.get(p.id_destino, "?"),
                orden_emb,
            ))
    return nomina


def debe_intercambiar(a: ItemNomina, b: ItemNomina, criterio: str) -> bool:
    if criterio == "1":
        ap1_a: str = normalizar_texto(a.apellido_paterno)
        ap1_b: str = normalizar_texto(b.apellido_paterno)
        if ap1_a != ap1_b:
            return ap1_a > ap1_b
        ap2_a: str = normalizar_texto(a.apellido_materno)
        ap2_b: str = normalizar_texto(b.apellido_materno)
        if ap2_a != ap2_b:
            return ap2_a > ap2_b
        nom_a: str = normalizar_texto(a.nombres)
        nom_b: str = normalizar_texto(b.nombres)
        if nom_a != nom_b:
            return nom_a > nom_b
        return a.asiento > b.asiento

    elif criterio == "2":
        nom_a = normalizar_texto(a.nombres)
        nom_b = normalizar_texto(b.nombres)
        if nom_a != nom_b:
            return nom_a > nom_b
        ap1_a = normalizar_texto(a.apellido_paterno)
        ap1_b = normalizar_texto(b.apellido_paterno)
        if ap1_a != ap1_b:
            return ap1_a > ap1_b
        ap2_a = normalizar_texto(a.apellido_materno)
        ap2_b = normalizar_texto(b.apellido_materno)
        if ap2_a != ap2_b:
            return ap2_a > ap2_b
        return a.asiento > b.asiento

    else:
        if a.asiento != b.asiento:
            return a.asiento > b.asiento
        if a.orden_embarque != b.orden_embarque:
            return a.orden_embarque > b.orden_embarque
        return normalizar_texto(a.apellido_paterno) > normalizar_texto(b.apellido_paterno)


def obtener_nomina_ordenada(id_viaje: int, criterio: str) -> list[ItemNomina]:
    resultado: list[ItemNomina] = list(construir_nomina(id_viaje))
    total: int = len(resultado)
    for pasada in range(total - 1):
        hubo_intercambio: bool = False
        for j in range(total - 1 - pasada):
            if debe_intercambiar(resultado[j], resultado[j + 1], criterio):
                aux: ItemNomina = resultado[j]
                resultado[j] = resultado[j + 1]
                resultado[j + 1] = aux
                hubo_intercambio = True
        if not hubo_intercambio:
            break
    return resultado
