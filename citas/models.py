from django.db import models

class Persona(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    fechaNacimiento = models.DateField()
    telefono = models.CharField(max_length=20)

    class Meta:
        abstract = True

class Cliente(Persona):
    direccion = models.CharField(max_length=200)

class Peluquero(Persona):
    especialidad = models.CharField(max_length=100)
    experiencia = models.CharField(max_length=100)

class Mascota(models.Model):
    nombre = models.CharField(max_length=100)
    raza = models.CharField(max_length=100)
    edad = models.IntegerField()
    dueño = models.ForeignKey(Cliente, on_delete=models.CASCADE)

class Cita(models.Model):
    ESTADOS = [
        ("PENDIENTE", "Pendiente"),
        ("CONFIRMADO", "Confirmado"),
        ("CANCELADO", "Cancelado"),
        ("FINALIZADO", "Finalizado")
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE)
    peluquero = models.ForeignKey(Peluquero, on_delete=models.CASCADE)

    fecha = models.DateField()
    horaInicio = models.TimeField()
    horaFin = models.TimeField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default="PENDIENTE")

    def __str__(self):
        return f"Cita {self.id} - {self.mascota.nombre}"
