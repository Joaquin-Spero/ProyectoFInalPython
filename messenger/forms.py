from django import forms
from .models import Message
from django.contrib.auth.models import User

class MessageForm(forms.ModelForm):
    # Desplegable para elegir a qué usuario mandarle el mensaje
    receiver = forms.ModelChoiceField(queryset=User.objects.all(), label="Destinatario", empty_label="Seleccioná un usuario")
    
    class Meta:
        model = Message
        fields = ['receiver', 'content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Escribí tu mensaje acá...'}),
        }