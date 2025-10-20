import requests

# Token Graphhopper
TOKEN = "a1718447-f5b5-4349-8dcc-04142228892c" 
BASE_URL = "https://graphhopper.com/api/1/route"

def obtener_ruta(origen, destino):
    params = {
    "point": [origen, destino],
    "vehicle": "car",
    "locale": "es",
    "instructions": True,   
    "calc_points": True,
    "key": TOKEN
}
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print("Error al obtener la ruta:", response.status_code)
        return None

def mostrar_ruta(datos):
    if not datos or "paths" not in datos:
        print("No se pudo obtener la ruta.")
        return

    ruta = datos["paths"][0]
    distancia_km = ruta["distance"] / 1000
    tiempo_min = ruta["time"] / 60000
    print(f"\nDistancia total: {distancia_km:.2f} km")
    print(f"Tiempo estimado: {tiempo_min:.2f} minutos\n")
    print("Instrucciones del viaje:")
    for step in ruta["instructions"]:
        distancia_step = step["distance"] / 1000
        print(f"- {step['text']} ({distancia_step:.2f} km)")

# Programa principal
def main():
    print("=== Bienvenido al planificador de rutas  ===")
    while True:
        origen = input("\nIngrese su ubicación de origen (o 's' para salir): ")
        if origen.lower() in ["s", "salir"]:
            print("Saliendo del programa. ¡Hasta luego!")
            break
        destino = input("Ingrese la ubicación de destino: ")
        if destino.lower() in ["s", "salir"]:
            print("Saliendo del programa. ¡Hasta luego!")
            break

        ruta = obtener_ruta(origen, destino)
        mostrar_ruta(ruta)

if __name__ == "__main__":
    main()