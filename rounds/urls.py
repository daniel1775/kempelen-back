from django.urls import path

from . import views

urlpatterns = [
    path("match-status", views.list_match_status), 
    path("players-rounds", views.list_players_rounds),
    path("single-player-round/<int:id>/", views.list_players_rounds)
]
