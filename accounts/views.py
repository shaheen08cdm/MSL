from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from players.models import Player
from teams.models import Team
from auction.models import AuctionResult


def get_user_role(user):
    if user.groups.filter(name='Admin').exists():
        return 'Admin'
    elif user.groups.filter(name='Manager').exists():
        return 'Manager'
    elif user.groups.filter(name='Viewer').exists():
        return 'Viewer'
    return None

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
    role = get_user_role(request.user)
    if role != 'Admin' and not request.user.is_superuser:
         return redirect('/spectator/')
    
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


def spectator_view(request):
    current_player = Player.objects.filter(is_sold=False).first()
    teams = Team.objects.all()
    recent_sales = AuctionResult.objects.order_by('-sold_at')[:10]

    current_bid = 0
    highest_bidder = None

    if current_player:
        from auction.models import Bid
        bid_history = Bid.objects.filter(player=current_player).order_by('-timestamp')
        if bid_history.exists():
            highest_bid = bid_history.first()
            current_bid = highest_bid.amount
            highest_bidder = highest_bid.team
        else:
            current_bid = current_player.base_price

    return render(request, 'msl/spectator.html', {
        'current_player': current_player,
        'current_bid': current_bid,
        'highest_bidder': highest_bidder,
        'teams': teams,
        'recent_sales': recent_sales,
    })