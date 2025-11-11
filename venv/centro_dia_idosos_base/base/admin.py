from django.contrib import admin
from .models import User, Paciente, Mes, Data, MensagemConvencional, MensagemEnfermagem

# Register your models here.

admin.site.register(User)
admin.site.register(Paciente)
admin.site.register(Mes)
admin.site.register(Data)
admin.site.register(MensagemConvencional)
admin.site.register(MensagemEnfermagem)
