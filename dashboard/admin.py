from django.contrib import admin
from .models import Cadastro_cliente, agendamento, professional
# Register your models here.
admin.site.register(Cadastro_cliente)
admin.site.register(agendamento)
admin.site.register(professional)