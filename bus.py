class Bus:
    def __init__(self, id_bus: int, patente: str, capacidad: int, estado: str) -> None:
        self.id_bus: int = id_bus
        self.patente: str = patente
        self.capacidad: int = capacidad
        self.estado: str = estado

    def __str__(self) -> str:
        return f"[{self.id_bus}] {self.patente} | Capacidad: {self.capacidad} | {self.estado}"

    def info(self) -> str:
        return f"""
        ID BUS: {self.id_bus} - PATENTE: {self.patente}
        CAPACIDAD: {self.capacidad} asientos
        ESTADO: {self.estado}
        """
