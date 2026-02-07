import requests
import json

print("=== PRUEBA DE API EXTERNA (JSONPlaceholder) ===")
print()

# 1. Probar varios endpoints
endpoints = ['posts', 'comments', 'albums', 'photos', 'todos', 'users']

for endpoint in endpoints:
    url = f'https://jsonplaceholder.typicode.com/{endpoint}'
    print(f"🔍 Probando: {url}")
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if isinstance(data, list):
            print(f"   ✅ OK - {len(data)} elementos")
            # Mostrar primer elemento como ejemplo
            if data:
                first_item = data[0]
                if 'title' in first_item:
                    print(f"   📝 Ejemplo: {first_item['title'][:50]}...")
                elif 'name' in first_item:
                    print(f"   📝 Ejemplo: {first_item['name'][:50]}...")
        else:
            print(f"   ✅ OK - Objeto individual")
            
        print()
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        print()

# 2. Probar métodos HTTP
print("\n=== PROBANDO DIFERENTES MÉTODOS HTTP ===")

# GET un post específico
print("\n1. GET /posts/1")
response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
print(f"   Status: {response.status_code}")
print(f"   Título: {response.json()['title']}")

# POST crear nuevo post
print("\n2. POST /posts")
new_post = {
    'title': 'Mi título',
    'body': 'Contenido del post',
    'userId': 1
}
response = requests.post('https://jsonplaceholder.typicode.com/posts', json=new_post)
print(f"   Status: {response.status_code}")
print(f"   ID creado: {response.json()['id']} (simulado)")

print("\n✅ ¡Pruebas completadas!")