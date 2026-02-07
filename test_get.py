import requests
import json

print("=== VERIFICANDO ERRORES CREADOS ===")

# 1. Ver todos los errores
print("\n1. GET /api/errors/")
response = requests.get("http://127.0.0.1:8000/api/errors/")
errors = response.json()
print(f"Total errores: {len(errors)}")

for error in errors:
    error_id = error.get("id", "N/A")
    error_code = error.get("code", "N/A")
    error_desc = error.get("description", "N/A")
    if len(error_desc) > 50:
        error_desc = error_desc[:50] + "..."
    print(f"  - Error {error_id}: {error_code} - {error_desc}")

# 2. Ver error específico por código
print("\n2. GET /api/errors/404/")
response = requests.get("http://127.0.0.1:8000/api/errors/404/")
if response.status_code == 200:
    error = response.json()
    print(f"  Encontrado: {error.get('description', 'N/A')}")
else:
    print(f"  No encontrado (status: {response.status_code})")

# 3. Ver estado del servidor
print("\n3. GET /api/status/")
response = requests.get("http://127.0.0.1:8000/api/status/")
status_data = response.json()
print(f"  Estado: {status_data.get('status', 'N/A')}")
print(f"  Fecha: {status_data.get('date', 'N/A')}")

# 4. Mostrar JSON completo (opcional)
print("\n4. JSON COMPLETO (/api/errors/):")
print(json.dumps(errors, indent=2))