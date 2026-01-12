from dataclasses import dataclass

@dataclass
class Usuario:
    nombre: str
    telefono: str
    calificacion: float = 5.0

    def __str__(self) -> str:
        return f"Usuario: {self.nombre} | Calificación:d {self.calificacion}"