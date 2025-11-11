from django.shortcuts import render, redirect
from .models import User, Paciente, Presenca, Mes, Data, MensagemEnfermagem, MensagemConvencional
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
import json
from django.http import JsonResponse
import datetime, calendar
import json

# from .models import User

# Create your views here.

def loginUser(request):
  if request.method == 'POST':
    email = request.POST.get('email')
    password = request.POST.get('password')
    try:
      user = User.objects.get(email=email)
    except:
      messages.error('Usuário não existe!')
    user = authenticate(email=email, password=password)
    if user is not None:
      login(request, user)
      return redirect('home')

    else:
      messages.error('Email ou Senha não existe!')


  context = {}
  return render(request, 'login.html', context)

def logoutUser(request):
   logout(request)
   return redirect('login')

def home(request):

  mes_atual = datetime.date.today().month
  if not request.user.is_authenticated:

    return redirect('login')

  context = {'mes_atual':mes_atual}
  return render(request, 'navegação.html', context)

def convencional(request):

  mensagens = MensagemConvencional.objects.all()

  mensagens_usuarios = []
  mensagens_ids = []
  mensagens_datas = []
  mes = []
  dia = []
  mensagens_content = []

  for mensagem in mensagens:
    mensagens_content.append(mensagem.body)
    mensagens_datas.append(mensagem.created)
    mensagens_ids.append(mensagem.pk)
    mensagens_usuarios.append(mensagem.usuario.username)
    mes.append(mensagem.created.month)
    dia.append(mensagem.created.day)

  allPosts = []

  for mensagem in mensagens:



          allPosts.append({
                "id": int(mensagem.pk),
                "username": f"{mensagem.usuario.username}",
                "date": f"{mensagem.created.strftime("%Y-%m-%d")}",
                "content": f"{mensagem.body}",
                
            })

  json_allPosts_list = json.dumps(allPosts)

  if request.method == 'POST':
    mensagem = request.POST.get('mensagem')
    MensagemConvencional.objects.create(usuario=request.user, body=mensagem)
    return redirect('convencional')

  context = {'allPosts_':allPosts,'mensagens':mensagens, 'usuarios':mensagens_usuarios,
              'ids':mensagens_ids, 'datas':mensagens_datas, 'content':mensagens_content, 'mes':mes, 'dia':dia}
  return render(request, 'Convencional.html', context)

def enfermagem(request):

  mensagens = MensagemEnfermagem.objects.all()

  mensagens_usuarios = []
  mensagens_ids = []
  mensagens_datas = []
  mes = []
  dia = []
  mensagens_content = []

  for mensagem in mensagens:
    mensagens_content.append(mensagem.body)
    mensagens_datas.append(mensagem.created)
    mensagens_ids.append(mensagem.pk)
    mensagens_usuarios.append(mensagem.usuario.username)
    mes.append(mensagem.created.month)
    dia.append(mensagem.created.day)

  allPosts = []

  for mensagem in mensagens:



          allPosts.append({
                "id": int(mensagem.pk),
                "username": f"{mensagem.usuario.username}",
                "date": f"{mensagem.created.strftime("%Y-%m-%d")}",
                "content": f"{mensagem.body}",
                
            })


  if request.method == 'POST':
    mensagem = request.POST.get('mensagem')
    MensagemEnfermagem.objects.create(usuario=request.user, body=mensagem)
    return redirect('enfermagem')

  context = {'allPosts_':allPosts,'mensagens':mensagens, 'usuarios':mensagens_usuarios,
              'ids':mensagens_ids, 'datas':mensagens_datas, 'content':mensagens_content, 'mes':mes, 'dia':dia}  
  return render(request, 'Enfermagem.html', context)

def presenca(request, pk):

  # if request.user.is_authenticated:
  #   hoje = datetime.date.today().month
  #   return redirect(presenca, pk=hoje)

  mes = Mes.objects.get(pk=pk)
  anterior_mes_id = mes.pk - 1
  proximo_mes_id = mes.pk + 1
  nome_mes = mes.mes.strftime("%B")
  num_days = calendar.monthrange(mes.mes.year, mes.mes.month)[1]
  days_list = []
  for day in range(1, num_days + 1):
    days_list.append(datetime.date(mes.mes.year, mes.mes.month,day))

  pacientes = Paciente.objects.all()

  dates = Data.objects.all()

  if request.method == "POST":
    data = request.POST.get('data_presenca')
    paciente = Paciente.objects.get(pk=int(request.POST.get('paciente')))
    Data.objects.create(data=data, paciente=paciente)
    return redirect('presenca', pk)
    

  context = {'dates':dates,'pacientes':pacientes, 'days_list':days_list, 'mes':mes, 'nome_mes':nome_mes, 'proximo':proximo_mes_id, 'anterior':anterior_mes_id}
  return render(request, 'presenca.html', context)

def cadastro(request):

  if request.method == "POST":

    matricula = request.POST.get("matricula")
    cor = request.POST.get("cor_raca")
    faixa_etaria = request.POST.get("faixa_etaria")
    status = request.POST.get("status")
    nome = request.POST.get("nome")
    nis = request.POST.get("nis")
    idade = int(request.POST.get("idade"))
    sexo = request.POST.get("sexo")
    data_nascimento = request.POST.get("data_nascimento")
    data_matricula_cdi = request.POST.get("data_matricula")
    data_desligamento = request.POST.get("data_desligamento") if request.POST.get("data_desligamento") else "Não Informado"
    motivo_desligamento = request.POST.get("motivo_desligamento") if request.POST.get("motivo_desligamento") else "Não Informado"


    lanche_tipo_2 = request.POST.get("lanche")
    dieta_especial = request.POST.get("dieta_especial")
    detalhes_dieta = request.POST.get("detalhes_dieta") if request.POST.get("detalhes_dieta") else "Não Informado"

    nao_recebe = "Sim" if request.POST.get("nao_recebe") else "Não"
    renda_m = "Sim" if request.POST.get("renda_minima") else "Não"
    bolsa_f = "Sim" if request.POST.get("bolsa_familia") else "Não"
    renda_cid = "Sim" if request.POST.get("renda_cidadao") else "Não"
    bpc_idoso = "Sim" if request.POST.get("bpc_idoso") else "Não"
    aposentado_pensionista = "Sim" if request.POST.get("aposentado") else "Não"

    acesso = request.POST.get("forma_de_acesso")

    observacao = request.POST.get("observacoes") if request.POST.get("observacoes") else "Não Informado"

    Paciente.objects.create(matricula=matricula,cor=cor,faixa_etaria=faixa_etaria,status=status,nome_paciente=nome,
                            nis=nis,idade=idade,sexo=sexo,data_nascimento=data_nascimento,data_matricula_cdi=data_matricula_cdi,data_desligamento=data_desligamento,
                            motivo_desligamento=motivo_desligamento,lanche_tipo_2=lanche_tipo_2,dieta_especial=dieta_especial,detalhes_dieta=detalhes_dieta,
                            nao_recebe=nao_recebe,renda_m=renda_m,bolsa_f=bolsa_f,renda_cid=renda_cid,bpc_idoso=bpc_idoso,aposentado_pensionista=aposentado_pensionista,
                            acesso=acesso,observacao=observacao
                            )


  context = {}
  return render(request, 'cadastro.html', context)

