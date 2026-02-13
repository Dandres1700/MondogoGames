from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import render

# LOGIN
def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")


    if request.method == "POST":
        username_or_email = request.POST.get("username")
        password = request.POST.get("password")

        # Permitir login con email
        if "@" in username_or_email:
            try:
                user_obj = User.objects.get(email=username_or_email)
                username = user_obj.username
            except User.DoesNotExist:
                messages.error(request, "Usuario no encontrado")
                return redirect("login")
        else:
            username = username_or_email

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Credenciales incorrectas")

    return render(request, "games/login.html")


# REGISTER
def register_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Las contraseñas no coinciden")
            return redirect("register")

        try:
            validate_password(password1)
        except ValidationError as e:
            for error in e.messages:
                messages.error(request, error)
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "El usuario ya existe")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "El correo ya está registrado")
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        login(request, user)
        return redirect("home")

    return render(request, "games/register.html")

@login_required
def dashboard(request):
    
    juegos = [
        {
            "nombre": "CyberStrike",
            "categoria": "Acción",
            "imagen": "games/img/game1.png"
        },
        {
            "nombre": "Dragon Hunt",
            "categoria": "Aventura",
            "imagen": "games/img/game2.png"
        },
        {
            "nombre": "Racing Rivals",
            "categoria": "Carreras",
            "imagen": "games/img/game3.png"
        },
    ]

    return render(request, "games/dashboard.html", {
        "juegos": juegos,
        "range": range(800)   # 👈 ESTO ES SOLO PARA MATRIX
    })
# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")

def home_redirect(request):
    return redirect("dashboard")


@login_required
def home_view(request):
    return render(request, 'games/home.html')