from django.db import models
from django.contrib.auth.models import User

class Person(models.Model):
    name = models.CharField(max_length=100)
    birth = models.DateField()
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    CASAS = [
        ('CAS', 'Casa'),
        ('APA', 'Apartamento'),
        ('TER', 'Terreno'),
    ]
    
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField()
    category = models.CharField(max_length=3, choices=CASAS)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date_published = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}, by {self.user.username}"