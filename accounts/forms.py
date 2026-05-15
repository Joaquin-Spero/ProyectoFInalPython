from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User
from django import forms
from .models import Profile

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Correo electrónico")
    class Meta:
        model = User
        fields = ['username', 'email']

class UserUpdateForm(UserChangeForm):
    password = None # Ocultamos el campo de password en este form
    email = forms.EmailField(label="Correo electrónico")
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar', 'bio', 'link']