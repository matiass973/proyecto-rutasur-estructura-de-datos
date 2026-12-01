class Viaje:
    def __init__(self, id_viaje: int, id_bus: int, fecha: str, hora: str, id_origen: int, id_destino: int, tarifa_base: int) -> None:
        self.id_viaje: int = id_viaje
        self.id_bus: int = id_bus
        self.fecha: str = fecha
        self.hora: str = hora
        self.id_origen: int = id_origen
        self.id_destino: int = id_destino
        self.tarifa_base: int = tarifa_base

    def __str__(self) -> str:
        return f"Viaje {self.id_viaje} | {self.fecha} {self.hora} | Bus {self.id_bus} | Tarifa base: ${self.tarifa_base}"

    def info(self) -> str:
        return f"""
        ID VIAJE: {self.id_viaje} - BUS: {self.id_bus}
        FECHA Y HORA: {self.fecha} {self.hora}
        ORIGEN ID: {self.id_origen} -> DESTINO ID: {self.id_destino}
        TARIFA BASE: ${self.tarifa_base}
        """
