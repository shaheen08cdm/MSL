from django.contrib import admin
from .models import Bid, AuctionResult

admin.site.register(Bid)
admin.site.register(AuctionResult)