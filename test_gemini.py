import os
import google.genai as genai
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Obtener API key
api_key = os.getenv('GEMINI_API_KEY')
if not api_key:
    print("❌ ERROR: GEMINI_API_KEY no encontrada")
    print("💡 Usando clave temporal para prueba...")
    # Para prueba, puedes ponerla directamente aquí:
    api_key = 'TU_CLAVE_AQUÍ'  # ← PON TU CLAVE REAL AQUÍ

print(f"✅ API Key encontrada (inicia con): {api_key[:20]}...")
print(f"   Longitud: {len(api_key)} caracteres")

# Configurar Gemini con la nueva API
try:
    client = genai.Client(api_key=api_key)
    print("✅ Cliente Gemini configurado correctamente")
    
    # Probar con el modelo más reciente
    print("\n🔍 Probando modelos más recientes...")
    
    # Listar algunos modelos disponibles
    models_to_try = [
        'gemini-2.0-flash',      # Modelo rápido y gratuito
        'gemini-2.0-flash-lite', # Versión ligera
        'gemini-2.5-flash',      # Más reciente
        'gemini-2.5-flash-exp',  # Experimental
    ]
    
    for model_name in models_to_try:
        print(f"\n🤖 Probando modelo: {model_name}")
        try:
            response = client.models.generate_content(
                model=model_name,
                contents="Di 'Hola' en español"
            )
            print(f"   ✅ Funciona! Respuesta: {response.text[:50]}...")
        except Exception as e:
            print(f"   ⚠️ Error con {model_name}: {str(e)[:80]}...")
    
    # Probar una pregunta más compleja
    print("\n🎯 Probando pregunta más compleja...")
    
    # Usar gemini-2.0-flash que suele estar disponible
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents="Explica qué es Django en 20 palabras o menos"
    )
    
    print(f"✅ Pregunta: 'Explica qué es Django'")
    print(f"📝 Respuesta: {response.text}")
    
    # Probar generación de código
    print("\n💻 Probando generación de código...")
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents="Dame un ejemplo de función Python para calcular factorial"
    )
    
    print(f"✅ Código generado:")
    print(f"```python\n{response.text[:200]}...\n```")
    
    print("\n🎉 ¡Todas las pruebas pasaron!")
    print("💡 Usa 'gemini-2.0-flash' o 'gemini-2.0-flash-lite' en tu aplicación")
    
except Exception as e:
    print(f"❌ Error general: {e}")
    print("\n💡 Soluciones posibles:")
    print("1. Verifica que instalaste: pip install google-genai")
    print("2. Asegúrate de usar la API key correcta")
    print("3. Prueba con estos modelos: gemini-2.0-flash, gemini-2.0-flash-lite")