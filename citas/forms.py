from django import forms
from .models import Cliente, Mascota, Peluquero, Cita

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "apellido", "fechaNacimiento", "telefono", "direccion"]

class PeluqueroForm(forms.ModelForm):
    class Meta:
        model = Peluquero
        fields = ["nombre", "apellido", "fechaNacimiento", "telefono", "especialidad", "experiencia"]

class MascotaForm(forms.ModelForm):
    class Meta:
        model = Mascota
        fields = ["nombre", "raza", "edad", "dueño"]  # ← CORREGIDO

class CitaForm(forms.ModelForm):
    class Meta:
        model = Cita
        fields = ["cliente", "mascota", "peluquero", "fecha", "horaInicio", "horaFin", "estado"]
