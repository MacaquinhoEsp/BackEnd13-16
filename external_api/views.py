import requests
from django.shortcuts import render

def api_test_view(request):
    # Datos para mostrar en la página
    context = {
        'api_name': 'JSONPlaceholder',
        'api_url': 'https://jsonplaceholder.typicode.com/',
        'endpoints': [
            {'name': 'Posts', 'url': '/posts'},
            {'name': 'Comments', 'url': '/comments'},
            {'name': 'Albums', 'url': '/albums'},
            {'name': 'Photos', 'url': '/photos'},
            {'name': 'Todos', 'url': '/todos'},
            {'name': 'Users', 'url': '/users'},
        ]
    }
    
    # Si el usuario selecciona un endpoint
    selected_endpoint = request.GET.get('endpoint', 'posts')
    if selected_endpoint:
        try:
            # Hacer la petición a la API externa
            response = requests.get(f'https://jsonplaceholder.typicode.com/{selected_endpoint}')
            data = response.json()
            
            # Limitar a 5 resultados para no saturar la vista
            context['api_data'] = data[:5] if isinstance(data, list) else [data]
            context['selected_endpoint'] = selected_endpoint
            context['total_results'] = len(data) if isinstance(data, list) else 1
            
        except Exception as e:
            context['error'] = f"Error al conectar con la API: {str(e)}"
    
    return render(request, 'external_api/index.html', context)