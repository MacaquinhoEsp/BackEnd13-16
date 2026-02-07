import os
import google.genai as genai
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Configurar la API key
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if not GEMINI_API_KEY:
    # Si no está en variables de entorno, pónla directamente aquí:
    GEMINI_API_KEY = 'AIzaSyBr-uf3qiYJGH-OBMukF-PQh8sEzhWrFwI'  # ← PON TU CLAVE REAL AQUÍ

def chat_view(request):
    """Vista principal del chatbot"""
    return render(request, 'chatbot/chat.html', {
        'api_key_configured': bool(GEMINI_API_KEY),
        'model_name': 'gemini-2.5-flash'  # Modelo que funciona
    })

@csrf_exempt
def get_ai_response(request):
    """Endpoint para obtener respuesta de la IA"""
    if request.method == 'POST':
        try:
            # Obtener el mensaje del usuario
            if request.content_type == 'application/json':
                data = json.loads(request.body)
                user_message = data.get('message', '')
            else:
                user_message = request.POST.get('message', '')
            
            if not user_message:
                return JsonResponse({
                    'success': False,
                    'error': 'No se proporcionó mensaje'
                })
            
            # Verificar que la API key esté configurada
            if not GEMINI_API_KEY:
                return JsonResponse({
                    'success': False,
                    'response': '⚠️ Error: API Key no configurada.'
                })
            
            # Configurar el cliente con la nueva API
            client = genai.Client(api_key=GEMINI_API_KEY)
            
            # Usar modelo que funciona (gemini-2.0-flash)
            model_name = 'gemini-2.5-flash'
            
            # Generar respuesta
            response = client.models.generate_content(
                model=model_name,
                contents=user_message
            )
            
            # Retornar la respuesta
            return JsonResponse({
                'success': True,
                'response': response.text,
                'model_used': model_name
            })
            
        except Exception as e:
            error_msg = str(e)
            # Sugerir modelo alternativo si falla
            if "not found" in error_msg.lower():
                error_msg += "\n💡 Prueba con: gemini-2.5-flash-lite"
            
            return JsonResponse({
                'success': False,
                'error': error_msg
            })
    
    return JsonResponse({
        'success': False,
        'error': 'Método no permitido'
    })