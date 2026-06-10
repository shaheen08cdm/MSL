from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from players.models import Player
from teams.models import Team
from .models import Bid, AuctionResult
from accounts.views import get_user_role

@login_required(login_url='/login/')
def auction_view(request):
    role = get_user_role(request.user)
    if role not in ['Admin', 'Manager']:
        return redirect('/spectator/')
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

    # Get all teams
    teams = Team.objects.all()

    # Handle form submission
    if request.method == 'POST':
        action = request.POST.get('action')
        player_id = request.POST.get('player_id')
        player = Player.objects.get(id=player_id)

        # Handle sold button
        if action == 'sold':
            last_bid = Bid.objects.filter(player=player).order_by('-timestamp').first()
            if last_bid:
                # Create auction result
                AuctionResult.objects.create(
                    player=player,
                    winning_team=last_bid.team,
                    final_price=last_bid.amount
                )
                # Update player status
                player.is_sold = True
                player.save()
                # Update team spent
                last_bid.team.spent += last_bid.amount
                last_bid.team.save()
                messages.success(request, f"{player.name} sold to {last_bid.team} for ₹{last_bid.amount}!")
            return redirect('/auction/')

        # Handle bid submission
        if action == 'bid':
            team_id = request.POST.get('team_id')
            increment = int(request.POST.get('increment', 100))

            if not team_id:
                messages.error(request, 'Please select a team!')
                return redirect('/auction/')

            team = Team.objects.get(id=team_id)

            # Calculate bid amount
            last_bid = Bid.objects.filter(player=player).order_by('-timestamp').first()
            if last_bid:
                amount = last_bid.amount + increment
            else:
                amount = player.base_price + increment

            # Budget validation
            if amount > team.remaining_budget():
                messages.error(request, f"{team.name} doesn't have enough budget!")
                return redirect('/auction/')

            # Save the bid
            Bid.objects.create(player=player, team=team, amount=amount)
            messages.success(request, f"Bid of ₹{amount} placed by {team.name}!")
            return redirect('/auction/')

    return render(request, 'msl/auction.html', {
        'current_player': current_player,
        'bid_history': bid_history,
        'current_bid': current_bid,
        'highest_bidder': highest_bidder,
        'next_bid': next_bid,
        'teams': teams,
    })