class Ciudad:
    def __init__(self, id_ciudad: int, nombre: str, posicion: int) -> None:
        self.id_ciudad: int = id_ciudad
        self.nombre: str = nombre
        self.posicion: int = posicion

    def __str__(self) -> str:
        return f"[{self.id_ciudad}] {self.nombre} (Posición {self.posicion})"

    def info(self) -> str:
        return f"ID: {self.id_ciudad} | CIUDAD: {self.nombre} | POSICIÓN: {self.posicion}"
