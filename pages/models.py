from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Título (Ej: Review Monitor QHD)")
    subtitle = models.CharField(max_length=200, verbose_name="Subtítulo")
    content = RichTextField(verbose_name="Contenido de la reseña")
    image = models.ImageField(upload_to='posts/', null=True, blank=True, verbose_name="Imagen del componente")
    date_published = models.DateField(auto_now_add=True, verbose_name="Fecha de publicación")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Autor")

    def __str__(self):
        return f"{self.title} - {self.author.username}"