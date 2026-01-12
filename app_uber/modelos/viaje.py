from dataclasses import dataclass
from modelos.usuario import Usuario
from modelos.conductor import Conductor

@dataclass
class Viaje:
    usuario: Usuario
    conductor: Conductor
    origen: str
    destino: str
    distancia_km: float

    def calcular_tarifa(self) -> float:
        tarifa_base = 1.50
        costo_km = 0.80
        return tarifa_base + (self.distancia_km * costo_km)