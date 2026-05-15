from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True, verbose_name="Foto de perfil")
    bio = models.TextField(max_length=500, blank=True, null=True, verbose_name="Biografía")
    link = models.URLField(max_length=200, blank=True, null=True, verbose_name="Link (Ej: Twitch/GitHub)")

    def __str__(self):
        return f"Perfil de {self.user.username}"