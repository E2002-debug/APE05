from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Mascota, Peluquero, Cita
from django.http import JsonResponse
from .forms import ClienteForm, MascotaForm, PeluqueroForm, CitaForm

def inicio(request):
    return render(request, "base.html")  # o el template que tenga tu HTML de prueba

# ======================================================
#            CRUD CLIENTE
# ======================================================

def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, "clientes/listar.html", {"clientes": clientes})


def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("listar_clientes")
    else:
        form = ClienteForm()

    return render(request, "clientes/crear.html", {"form": form})


def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)

    if request.method == "POST":
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect("listar_clientes")
    else:
        form = ClienteForm(instance=cliente)

    return render(request, "clientes/editar.html", {"form": form})


def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    cliente.delete()
    return redirect("listar_clientes")


# ======================================================
#            CRUD MASCOTA
# ======================================================

def listar_mascotas(request):
    mascotas = Mascota.objects.all()
    return render(request, "mascotas/listar.html", {"mascotas": mascotas})


def crear_mascota(request):
    if request.method == "POST":
        form = MascotaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("listar_mascotas")
    else:
        form = MascotaForm()

    return render(request, "mascotas/crear.html", {"form": form})


def editar_mascota(request, id):
    mascota = get_object_or_404(Mascota, id=id)

    if request.method == "POST":
        form = MascotaForm(request.POST, instance=mascota)
        if form.is_valid():
            form.save()
            return redirect("listar_mascotas")
    else:
        form = MascotaForm(instance=mascota)

    return render(request, "mascotas/editar.html", {"form": form})


def eliminar_mascota(request, id):
    mascota = get_object_or_404(Mascota, id=id)
    mascota.delete()
    return redirect("listar_mascotas")


# ======================================================
#            CRUD PELUQUERO
# ======================================================

def listar_peluqueros(request):
    peluqueros = Peluquero.objects.all()
    return render(request, "peluqueros/listar.html", {"peluqueros": peluqueros})


def crear_peluquero(request):
    if request.method == "POST":
        form = PeluqueroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("listar_peluqueros")
    else:
        form = PeluqueroForm()

    return render(request, "peluqueros/crear.html", {"form": form})


def editar_peluquero(request, id):
    peluquero = get_object_or_404(Peluquero, id=id)

    if request.method == "POST":
        form = PeluqueroForm(request.POST, instance=peluquero)
        if form.is_valid():
            form.save()
            return redirect("listar_peluqueros")
    else:
        form = PeluqueroForm(instance=peluquero)

    return render(request, "peluqueros/editar.html", {"form": form})


def eliminar_peluquero(request, id):
    peluquero = get_object_or_404(Peluquero, id=id)
    peluquero.delete()
    return redirect("listar_peluqueros")


# ======================================================
#            CRUD CITA
# ======================================================

def listar_citas(request):
    citas = Cita.objects.all()
    return render(request, "citas/listar.html", {"citas": citas})


def crear_cita(request):
    if request.method == "POST":
        form = CitaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("listar_citas")
    else:
        form = CitaForm()

    return render(request, "citas/crear.html", {"form": form})


def editar_cita(request, id):
    cita = get_object_or_404(Cita, id=id)

    if request.method == "POST":
        form = CitaForm(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            return redirect("listar_citas")
    else:
        form = CitaForm(instance=cita)

    return render(request, "citas/editar.html", {"form": form})


def eliminar_cita(request, id):
    cita = get_object_or_404(Cita, id=id)
    cita.delete()
    return redirect("listar_citas")



def api_clientes(request):
    clientes = list(Cliente.objects.values())
    return JsonResponse(clientes, safe=False)

def api_peluqueros(request):
    peluqueros = list(Peluquero.objects.values())
    return JsonResponse(peluqueros, safe=False)

def api_mascotas(request):
    mascotas = list(Mascota.objects.values())
    return JsonResponse(mascotas, safe=False)

def api_citas(request):
    citas = list(Cita.objects.values())
    return JsonResponse(citas, safe=False)
