from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from players.models import Player
from teams.models import Team
from .models import Bid, AuctionResult

@login_required(login_url='/login/')
def auction_view(request):
    # Get first unsold player
    current_player = Player.objects.filter(is_sold=False).first()
    
    # Get bid history for current player
    bid_history = []
    current_bid = 0
    highest_bidder = None
    next_bid = 0

    if current_player:
        bid_history = Bid.objects.filter(player=current_player).order_by('-timestamp')
        if bid_history.exists():
            highest_bid = bid_history.first()
            current_bid = highest_bid.amount
            highest_bidder = highest_bid.team
        else:
            current_bid = current_player.base_price
        next_bid = current_bid + 100

    # Handle bid submission
    if request.method == 'POST':
        player_id = request.POST.get('player_id')
        increment = int(request.POST.get('increment', 100))
        player = Player.objects.get(id=player_id)
        
        # Get first team for now (we'll improve this later)
        team = Team.objects.first()
        
        # Calculate bid amount
        last_bid = Bid.objects.filter(player=player).order_by('-timestamp').first()
        if last_bid:
            amount = last_bid.amount + increment
        else:
            amount = player.base_price + increment

        # Save the bid
        Bid.objects.create(player=player, team=team, amount=amount)
        return redirect('/auction/')

    return render(request, 'msl/auction.html', {
        'current_player': current_player,
        'bid_history': bid_history,
        'current_bid': current_bid,
        'highest_bidder': highest_bidder,
        'next_bid': next_bid,
    })