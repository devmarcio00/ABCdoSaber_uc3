from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import render

# Create your views here.
def listar(request):
    return render(request, 'titulo/listarTitulos.html')

def cadastrar(request):
    return render(request,'t1itulo/cadastroTitulos.html')






