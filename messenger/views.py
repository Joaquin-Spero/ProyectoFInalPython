from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Message
from .forms import MessageForm
from django.contrib.auth.models import User

@login_required
def inbox(request):
    # Traemos los mensajes donde el usuario actual es el destinatario
    recibidos = Message.objects.filter(receiver=request.user)
    # Traemos los mensajes que envió el usuario
    enviados = Message.objects.filter(sender=request.user)
    return render(request, 'messenger/inbox.html', {'recibidos': recibidos, 'enviados': enviados})

@login_required
def send_message(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            mensaje = form.save(commit=False)
            mensaje.sender = request.user # El remitente se asigna solo
            mensaje.save()
            messages.success(request, "¡Mensaje enviado correctamente!")
            return redirect('inbox')
    else:
        form = MessageForm()
        # Truco: Quitamos al propio usuario de la lista para que no se mande mensajes a sí mismo
        form.fields['receiver'].queryset = User.objects.exclude(id=request.user.id)

    return render(request, 'messenger/send_message.html', {'form': form})