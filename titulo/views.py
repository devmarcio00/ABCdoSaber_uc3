from django.shortcuts import HttpResponse
from django.shortcuts import render

# Create your views here.

def show_view(request):
    return HttpResponse('Oi, eu estou aqui!</p>')