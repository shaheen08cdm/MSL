from django.contrib import admin
from django.urls import path
from accounts.views import login_view, dashboard_view, logout_view, teams_view, players_view, spectator_view
from auction.views import auction_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('logout/', logout_view, name='logout'),
    path('teams/', teams_view, name='teams'),
    path('players/', players_view, name='players'),
    path('auction/', auction_view, name='auction'),
    path('spectator/', spectator_view, name='spectator'),
]