from django.http import HttpResponse

def hola_nombre(request):
    return HttpResponse("<h1>Hola, mi nombre es Claudio Rafael Lugones Taboada</h1>")