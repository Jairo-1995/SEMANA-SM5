from dataclasses import dataclass

@dataclass
class Conductor:
    nombre: str
    vehiculo: str
    disponible: bool = True

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Ocupado"
        return f"Conductor: {self.nombre} | Vehículo: {self.vehiculo} | {estado}"