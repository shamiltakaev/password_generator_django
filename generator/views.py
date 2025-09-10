import random
from django.shortcuts import render
from string import ascii_uppercase, ascii_lowercase, digits, punctuation


# Create your views here.
def home(request):
    return render(request, "generator/home.html")

def password(request):
    generated_password = ""
    
    characters = list(ascii_lowercase)
    
    if request.GET.get("uppercase"):
        characters.extend(ascii_uppercase)
    if request.GET.get("specials"):
        characters.extend(punctuation)
    if request.GET.get("numbers"):
        characters.extend(digits)
    
    
    
    length = int(request.GET.get("length", 8))
    
    for i in range(length):
        generated_password += random.choice(characters)
        
    return render(request, "generator/password.html", {"password": generated_password})

def author(request):
    return render(request, "generator/author.html")