from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from players.models import Player
from teams.models import Team


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, 'msl/login.html', {'error': 'Invalid credentials'})
    return render(request, 'msl/login.html')

@login_required(login_url='/login/')
def dashboard_view(request):
    players = Player.objects.all()
    teams = Team.objects.all()
    total_players = players.count()
    total_teams = teams.count()
    sold_players = players.filter(is_sold=True).count()
    remaining_players = players.filter(is_sold=False).count()

    return render(request, 'msl/dashboard.html', {
        'players': players,
        'total_players': total_players,
        'total_teams': total_teams,
        'sold_players': sold_players,
        'remaining_players': remaining_players,
    })

def logout_view(request):
    logout(request)
    return redirect('/login/')

@login_required(login_url='/login/')
def teams_view(request):
    teams = Team.objects.all()
    return render(request, 'msl/teams.html', {
        'teams': teams,
    })

@login_required(login_url='/login/')
def players_view(request):
    players = Player.objects.all()
    return render(request, 'msl/players.html', {
        'players': players,
    })