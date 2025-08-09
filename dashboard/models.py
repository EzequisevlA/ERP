from django.db import models
import datetime

class Cadastro_cliente(models.Model):
    name = models.CharField(max_length=80)
    joint = models.DateField(default=datetime.date.today)
    email = models.EmailField()
    booked_history = models.IntegerField(default=0)
    def __str__(self):
        return self.name


class professional(models.Model):
    name= models.CharField(max_length=80)
     
    def __str__(self):
        return self.name

class agendamento(models.Model):
    customer = models.ForeignKey(Cadastro_cliente, on_delete=models.CASCADE, related_name='agendamentos')
    professional_booked = models.ForeignKey(professional, on_delete=models.CASCADE, related_name='professional')
    date = models.DateField()
    hour = models.TimeField()
    def __str__(self):
        return f"agendamento de {self.customer.name} em {self.date} às {self.hour}"
