import requests
import json

print("=== TESTING POST TO /api/errors/create/ ===")
print()

url = "http://127.0.0.1:8000/api/errors/create/"

# Primer error a crear
error_data = {
    "code": 404,
    "description": "Page not found - The requested URL was not found on this server"
}

print(f"Enviando POST a: {url}")
print(f"Datos: {error_data}")
print("-" * 50)

try:
    # Hacer la petición POST
    response = requests.post(url, json=error_data)
    
    print(f"✅ Status Code: {response.status_code}")
    
    if response.status_code == 201:
        print("🎉 ¡ÉXITO! Error creado correctamente")
        result = response.json()
        print()
        print("=== DATOS DEL ERROR CREADO ===")
        print(f"ID: {result[
id]}")
        print(f"Code: {result[code]}")
        print(f"Description: {result[description]}")
        print(f"Date: {result[date]}")
    else:
        print(f"❌ Error: {response.status_code}")
        print(f"Respuesta: {response.text}")
        
except Exception as e:
    print(f"💥 Excepción: {e}")

