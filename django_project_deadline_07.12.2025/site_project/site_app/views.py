from django.shortcuts import render, get_object_or_404
from .models import Characters, Starships

def characters_list(request):
    characters = Characters.objects.all()
    return render(request,"characters_list.html",{"characters":characters})

def character_detail(request,pk):
    character = get_object_or_404(Characters,pk=pk)
    return render(request,"character_detail.html",{"character":character})

def starship_detail(request,pk):
    starship = get_object_or_404(Starships,pk=pk)
    return render(request,"starship_detail.html",{"starship":starship})

