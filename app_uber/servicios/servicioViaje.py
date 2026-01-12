class ServicioViaje:
    def iniciar_viaje(self, viaje):
        if viaje.conductor.disponible:
            viaje.conductor.disponible = False
            total = viaje.calcular_tarifa()
            return f"🚗 Viaje iniciado | Total a pagar: ${total:.2f}"
        else:
            return "❌ No hay conductores disponibles"