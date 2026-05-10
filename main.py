from abc import ABC, abstractmethod
import logging

# =========================
# CONFIGURACIÓN DE LOGS
# =========================

logging.basicConfig(
    filename="logs.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# =========================
# EXCEPCIONES PERSONALIZADAS
# =========================

class ServicioNoDisponibleError(Exception):
    pass

class ReservaInvalidaError(Exception):
    pass

# =========================
# CLASE ABSTRACTA ENTIDAD
# =========================

class Entidad(ABC):

    @abstractmethod
    def mostrar_info(self):
        pass

# =========================
# CLASE CLIENTE
# =========================

class Cliente(Entidad):

    def __init__(self, nombre, correo):

        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")

        if "@" not in correo:
            raise ValueError("Correo inválido")

        self.__nombre = nombre
        self.__correo = correo

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    def mostrar_info(self):
        return f"Cliente: {self.__nombre} - {self.__correo}"

# =========================
# CLASE ABSTRACTA SERVICIO
# =========================

class Servicio(ABC):

    def __init__(self, nombre, precio):

        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero")

        self.nombre = nombre
        self.precio = precio

    @abstractmethod
    def calcular_costo(self, tiempo):
        pass

    @abstractmethod
    def descripcion(self):
        pass

# =========================
# SERVICIO RESERVA SALA
# =========================

class ReservaSala(Servicio):

    def calcular_costo(self, horas=1):
        return self.precio * horas

    def descripcion(self):
        return "Servicio de reserva de salas"

# =========================
# SERVICIO ALQUILER EQUIPO
# =========================

class AlquilerEquipo(Servicio):

    def calcular_costo(self, dias=1):
        return self.precio * dias

    def descripcion(self):
        return "Servicio de alquiler de equipos"

# =========================
# SERVICIO ASESORIA
# =========================

class AsesoriaEspecializada(Servicio):

    def calcular_costo(self, sesiones=1):
        return self.precio * sesiones

    def descripcion(self):
        return "Servicio de asesoría especializada"

# =========================
# CLASE RESERVA
# =========================

class Reserva:

    def __init__(self, cliente, servicio, duracion):

        if duracion <= 0:
            raise ReservaInvalidaError(
                "La duración debe ser mayor que cero"
            )

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"

    def procesar(self):

        try:

            costo = self.servicio.calcular_costo(
                self.duracion
            )

            self.confirmar()

            print("\nReserva procesada correctamente")
            print("--------------------------------")
            print("Cliente:", self.cliente.get_nombre())
            print("Servicio:", self.servicio.descripcion())
            print("Costo total:", costo)
            print("Estado:", self.estado)

        except Exception as e:

            self.cancelar()

            logging.error(e)

            raise Exception(
                "Error procesando la reserva"
            ) from e

# =========================
# INICIO DEL SISTEMA
# =========================

print("SISTEMA SOFTWARE FJ")
print("==============================")

# =========================
# OPERACIÓN 1
# CLIENTE CORRECTO
# =========================

try:

    cliente1 = Cliente(
        "Jaime Gabriel",
        "jaime@gmail.com"
    )

    print("\nCliente registrado correctamente")

except Exception as e:

    print("Error:", e)
    logging.error(e)

# =========================
# OPERACIÓN 2
# CLIENTE INCORRECTO
# =========================

try:

    cliente2 = Cliente(
        "Maria",
        "correo_invalido"
    )

except Exception as e:

    print("\nError:", e)
    logging.error(e)

# =========================
# OPERACIÓN 3
# SERVICIO CORRECTO
# =========================

try:

    sala = ReservaSala(
        "Sala VIP",
        50000
    )

    print("\nServicio creado correctamente")

except Exception as e:

    print("Error:", e)
    logging.error(e)

# =========================
# OPERACIÓN 4
# SERVICIO INCORRECTO
# =========================

try:

    servicio_error = ReservaSala(
        "Sala Básica",
        -100
    )

except Exception as e:

    print("\nError:", e)
    logging.error(e)

# =========================
# OPERACIÓN 5
# OTRO SERVICIO
# =========================

try:

    equipos = AlquilerEquipo(
        "Portátiles",
        30000
    )

    print("\nServicio de equipos creado")

except Exception as e:

    print("Error:", e)
    logging.error(e)

# =========================
# OPERACIÓN 6
# ASESORIA
# =========================

try:

    asesoria = AsesoriaEspecializada(
        "Asesoría Python",
        80000
    )

    print("\nAsesoría creada correctamente")

except Exception as e:

    print("Error:", e)
    logging.error(e)

# =========================
# OPERACIÓN 7
# RESERVA EXITOSA
# =========================

try:

    reserva1 = Reserva(
        cliente1,
        sala,
        3
    )

    reserva1.procesar()

except Exception as e:

    print("Error:", e)
    logging.error(e)

# =========================
# OPERACIÓN 8
# OTRA RESERVA
# =========================

try:

    reserva2 = Reserva(
        cliente1,
        equipos,
        2
    )

    reserva2.procesar()

except Exception as e:

    print("Error:", e)
    logging.error(e)

# =========================
# OPERACIÓN 9
# RESERVA INVÁLIDA
# =========================

try:

    reserva3 = Reserva(
        cliente1,
        asesoria,
        -1
    )

    reserva3.procesar()

except Exception as e:

    print("\nError:", e)
    logging.error(e)

# =========================
# OPERACIÓN 10
# FINALIZACIÓN
# =========================

finally:

    print("\nSistema ejecutado correctamente")