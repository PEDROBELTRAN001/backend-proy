import requests
from django.http import JsonResponse, HttpResponse
from .models import Tarea # Asegúrate de que esto esté si usas modelos

# La función que Django no encontraba
def lista_tareas(request):
    return JsonResponse({"mensaje": "Aquí irán tus tareas"}, safe=False)

def obtener_pokemon(request, nombre):
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre.lower()}"
    try:
        respuesta = requests.get(url)
        if respuesta.status_code == 200:
            datos = respuesta.json()
            resultado = {
                "nombre": datos["name"],
                "id": datos["id"],
                "imagen": datos["sprites"]["front_default"],
                "abilities": [habilidad["ability"]["name"] for habilidad in datos["abilities"]],
            }
            return JsonResponse(resultado)
        return JsonResponse({"error": "No encontrado"}, status=404)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

def home(request):
    return HttpResponse("<h1>¡Bienvenido al Backend!</h1>")