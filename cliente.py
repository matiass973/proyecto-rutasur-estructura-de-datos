class Cliente:
    def __init__(self, id_cliente: int, rut: str, nombres: str, apellido_paterno: str, apellido_materno: str, contacto: str) -> None:
        self.id_cliente: int = id_cliente
        self.rut: str = rut
        self.nombres: str = nombres
        self.apellido_paterno: str = apellido_paterno
        self.apellido_materno: str = apellido_materno
        self.contacto: str = contacto

    def nombre_completo(self) -> str:
        return f"{self.nombres} {self.apellido_paterno} {self.apellido_materno}"

    def __str__(self) -> str:
        return f"[{self.id_cliente}] {self.rut} - {self.nombre_completo()} ({self.contacto})"

    def info(self) -> str:
        return f"""
        ID CLIENTE: {self.id_cliente} - RUT: {self.rut}
        NOMBRE: {self.nombre_completo()}
        CONTACTO: {self.contacto}
        """
