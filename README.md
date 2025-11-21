# APE05

Peluquería Canina - Práctica HTTP/REST
1. Objetivo de la práctica

Implementar peticiones HTTP simuladas (GET) desde el frontend a endpoints de Django.

Registrar y analizar los resultados mediante herramientas de desarrollo del navegador.

Documentar los tiempos de respuesta, códigos de estado y comportamiento de CORS.

2. Requisitos / Instalación
Requisitos previos

Python 3.11 o superior

Git (opcional, para clonar repositorio)

Navegador moderno (Chrome, Firefox, Edge)

Editor de código (VS Code recomendado)

3. Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd practica_citas

4. Crear entorno virtual
python -m venv venv

5. Activar entorno virtual

Windows:

venv\Scripts\activate


Linux/Mac:

source venv/bin/activate

6. Instalar Django y dependencias

Si no tienes pip actualizado:

python -m pip install --upgrade pip


Instalar Django:

pip install django


Instalar otras dependencias (si tienes un requirements.txt):

pip install -r requirements.txt

7. Configurar la base de datos

Aplicar migraciones:

python manage.py migrate


Opcional: cargar datos de prueba si tienes un initial_data.json:

python manage.py loaddata initial_data.json

8. Levantar el servidor
python manage.py runserver


Abrir en el navegador: http://127.0.0.1:8000/

9. Pruebas de peticiones HTTP

Se realizaron pruebas de GET a los endpoints:

/api/clientes/

/api/peluqueros/

/api/mascotas/

/api/citas/

Se registraron en la consola y en la pestaña Network de DevTools:

URL solicitada

Método usado

Código de estado

Tiempo de respuesta

Observaciones de CORS

Ejemplo de tabla de resultados
Método	URL	Código de estado	Tiempo de respuesta	Observaciones CORS
GET	/api/clientes/	200	25 ms	Permitido
GET	/api/peluqueros/	200	30 ms	Permitido
GET	/api/mascotas/	200	28 ms	Permitido
GET	/api/citas/	200	27 ms	Permitido
