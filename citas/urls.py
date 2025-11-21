from django.urls import path
from . import views

urlpatterns = [

    path('', views.inicio, name='inicio'),


    # -------------------------------
    # CLIENTES
    # -------------------------------
    path("clientes/", views.listar_clientes, name="listar_clientes"),
    path("clientes/crear/", views.crear_cliente, name="crear_cliente"),
    path("clientes/editar/<int:id>/", views.editar_cliente, name="editar_cliente"),
    path("clientes/eliminar/<int:id>/", views.eliminar_cliente, name="eliminar_cliente"),

    # -------------------------------
    # MASCOTAS
    # -------------------------------
    path("mascotas/", views.listar_mascotas, name="listar_mascotas"),
    path("mascotas/crear/", views.crear_mascota, name="crear_mascota"),
    path("mascotas/editar/<int:id>/", views.editar_mascota, name="editar_mascota"),
    path("mascotas/eliminar/<int:id>/", views.eliminar_mascota, name="eliminar_mascota"),

    # -------------------------------
    # PELUQUEROS
    # -------------------------------
    path("peluqueros/", views.listar_peluqueros, name="listar_peluqueros"),
    path("peluqueros/crear/", views.crear_peluquero, name="crear_peluquero"),
    path("peluqueros/editar/<int:id>/", views.editar_peluquero, name="editar_peluquero"),
    path("peluqueros/eliminar/<int:id>/", views.eliminar_peluquero, name="eliminar_peluquero"),

    # -------------------------------
    # CITAS
    # -------------------------------
    path("citas/", views.listar_citas, name="listar_citas"),
    path("citas/crear/", views.crear_cita, name="crear_cita"),
    path("citas/editar/<int:id>/", views.editar_cita, name="editar_cita"),
    path("citas/eliminar/<int:id>/", views.eliminar_cita, name="eliminar_cita"),

    path('api/clientes/', views.api_clientes, name='api_clientes'),
    path('api/peluqueros/', views.api_peluqueros, name='api_peluqueros'),
    path('api/mascotas/', views.api_mascotas, name='api_mascotas'),
    path('api/citas/', views.api_citas, name='api_citas'),

]
