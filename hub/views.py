from django.shortcuts import render

def index(request):
    return render(request, "hub/index.html")

def jogo(request):
    return render(request, "hub/jogo.html")

def aulas(request):
    return render(request, "hub/aulas.html")

