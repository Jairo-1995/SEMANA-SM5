from modelos.conductor import Conductor
from modelos.usuario import Usuario
from modelos.viaje import Viaje
from servicios.servicioViaje import ServicioViaje

def main():
    # Crear usuario
    usuario1 = Usuario("Carlos Pérez", "0991234567")

    # Crear conductor
    conductor1 = Conductor("Juan Gómez", "Toyota Corolla")

    # Crear viaje
    viaje1 = Viaje(
    usuario=usuario1,
    conductor=conductor1,
    origen="Centro",
    destino="Aeropuerto",
    distancia_km=12.5
    )

    # Servicio
    servicio = ServicioViaje()

    # Mostrar información
    print(usuario1)
    print(conductor1)
    print(servicio.iniciar_viaje(viaje1))

    if __name__ == "__main__":
      main()