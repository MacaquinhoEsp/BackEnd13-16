from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Person, Product
from . import forms

def myapp_view(request):
    return render(request, 'myapp/myapp.html')

def homepage(request):
    persons = Person.objects.all()
    return render(request, 'myapp/home.html', {'persons': persons})

def person_detail(request, slug):
    person = Person.objects.get(slug=slug)
    return render(request, 'myapp/person.html', {'person': person})

def user_list(request):
    users = User.objects.all()
    return render(request, 'myapp/users.html', {'users': users})


@login_required(login_url="/users/login/")
def product_list_view(request):
    # Obtener los últimos 20 productos ordenados por fecha
    product_list = Product.objects.all().order_by('-date_published')[:20]
    
    if request.method == 'POST':
        form = forms.UploadProduct(request.POST)
        if form.is_valid():
            # ✅ GUARDADO SEGURO DEL PRODUCTO
            new_product = form.save(commit=False)
            new_product.user = request.user  # Esto funciona correctamente
            new_product.save()
            
            # Redirigir para evitar reenvío del formulario
            return redirect('myapp:product_list')
    else:
        form = forms.UploadProduct()
    
    return render(request, 'myapp/product_list.html', {
        'product_list': product_list,
        'form': form
    })