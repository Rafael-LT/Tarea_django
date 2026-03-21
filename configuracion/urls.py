from django.contrib import admin
from django.urls import path
from inicio.views import hola_nombre  # Importamos desde la app 'inicio'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', hola_nombre), # Esto hará que se vea en la página principal
]