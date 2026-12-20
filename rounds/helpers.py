import random

from players.models import Player
from .models import Round, PlayerRound

def calculate_first_round(list_players: list[Player], first_round: Round):
    players_ordered = sorted(list_players, key=lambda player: player.elo, reverse=True)

    mid = len(players_ordered) // 2

    top_half = players_ordered[:mid]
    bottom_half = players_ordered[mid:]

    parings: list[PlayerRound] = []

    for i in range(0, len(top_half), 1):
        player_one = top_half[i]
        player_two = bottom_half[i]

        random_number = random.randint(0, 1)

        player_round_to_create: PlayerRound
        if random_number == 0:
            player_round_to_create = PlayerRound(player_white=player_one, player_black=player_two, single_round=first_round)
        else:
            player_round_to_create = PlayerRound(player_white=player_two, player_black=player_one, single_round=first_round)

        parings.append(player_round_to_create)

    PlayerRound.objects.bulk_create(parings)    


