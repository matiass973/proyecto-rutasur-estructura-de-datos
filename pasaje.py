class Pasaje:
    def __init__(self, id_pasaje: int, id_viaje: int, id_cliente: int, id_origen: int, id_destino: int, asiento: int, valor: int, estado: str) -> None:
        self.id_pasaje: int = id_pasaje
        self.id_viaje: int = id_viaje
        self.id_cliente: int = id_cliente
        self.id_origen: int = id_origen
        self.id_destino: int = id_destino
        self.asiento: int = asiento
        self.valor: int = valor
        self.estado: str = estado

    def __str__(self) -> str:
        return f"Pasaje {self.id_pasaje} | Viaje {self.id_viaje} | Asiento {self.asiento} | ${self.valor} ({self.estado})"

    def info(self) -> str:
        return f"""
        ID PASAJE: {self.id_pasaje} - VIAJE: {self.id_viaje}
        CLIENTE ID: {self.id_cliente} - ASIENTO: {self.asiento}
        TRAMO: {self.id_origen} -> {self.id_destino}
        VALOR: ${self.valor} - ESTADO: {self.estado}
        """
