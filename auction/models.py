from django.db import models
from players.models import Player
from teams.models import Team

class Bid(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    amount = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.team} bid ₹{self.amount} for {self.player}"

class AuctionResult(models.Model):
    player = models.OneToOneField(Player, on_delete=models.CASCADE)
    winning_team = models.ForeignKey(Team, on_delete=models.CASCADE)
    final_price = models.IntegerField()
    sold_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player} sold to {self.winning_team} for ₹{self.final_price}"