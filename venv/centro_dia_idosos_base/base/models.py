from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
  username = models.CharField(max_length=100)
  email = models.EmailField(unique=True, max_length=100)

  USERNAME_FIELD = 'email'
  REQUIRED_FIELDS = ['username']

class Paciente(models.Model):
 
#  dados
 
  matricula = models.CharField(max_length=100)
  cor = models.CharField(max_length=100)
  faixa_etaria = models.CharField(max_length=100)
  status = models.CharField(max_length=100)
  nome = models.CharField(max_length=100,name='nome_paciente')
  nis = models.CharField(max_length=100)
  idade = models.IntegerField()
  sexo = models.CharField(max_length=100)
  data_nascimento = models.CharField(max_length=100)
  data_matricula_cdi = models.CharField(max_length=100)
  data_desligamento = models.CharField(max_length=100)
  motivo_desligamento = models.TextField(max_length=600)

  # dieta

  lanche_tipo_2 = models.CharField(max_length=100)
  dieta_especial = models.CharField(max_length=100)
  detalhes_dieta = models.TextField(max_length=600)

  # beneficios
  
  nao_recebe = models.CharField(max_length=100)
  renda_m = models.CharField(max_length=100)
  bolsa_f = models.CharField(max_length=100)
  renda_cid = models.CharField(max_length=100)
  bpc_idoso = models.CharField(max_length=100)
  aposentado_pensionista = models.CharField(max_length=100)

  # forma de acesso

  acesso = models.CharField(max_length=100)

  observacao = models.TextField(max_length=600)
  
  def __str__(self):
    return self.nome_paciente
  
class Presenca(models.Model):
  state_data = models.JSONField(default=dict)

class Mes(models.Model):
  mes = models.DateField()

class Data(models.Model):
  data = models.DateField()
  paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, null=True)

class MensagemConvencional(models.Model):
  usuario = models.ForeignKey(User, on_delete=models.CASCADE)
  body = models.TextField()
  created = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['-created']

  def __str__(self):
    return self.body
  
class MensagemEnfermagem(models.Model):
  usuario = models.ForeignKey(User, on_delete=models.CASCADE)
  body = models.TextField()
  created = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['-created']

  def __str__(self):
    return self.body