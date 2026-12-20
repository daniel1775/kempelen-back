import random

from players.models import Player
from .models import Round, PlayerRound

def calculate_first_round(list_players: list[Player], first_round: Round, score_byes: float):
    players_ordered = sorted(list_players, key=lambda player: player.elo, reverse=True)

    is_odd = len(players_ordered) % 2 == 1

    pairings: list[PlayerRound] = []

    if is_odd:
        last_player = players_ordered[len(players_ordered) - 1]
        player_round_to_create = PlayerRound(player_black=last_player, single_round=first_round, result=score_byes)
        pairings.append(player_round_to_create)

        players_ordered.pop()

    mid = len(players_ordered) // 2

    top_half = players_ordered[:mid]
    bottom_half = players_ordered[mid:]

    for i in range(0, len(top_half), 1):
        player_one = top_half[i]
        player_two = bottom_half[i]

        random_number = random.randint(0, 1)

        player_round_to_create: PlayerRound
        if random_number == 0:
            player_round_to_create = PlayerRound(player_white=player_one, player_black=player_two, single_round=first_round)
        else:
            player_round_to_create = PlayerRound(player_white=player_two, player_black=player_one, single_round=first_round)

        pairings.append(player_round_to_create)
    

    PlayerRound.objects.bulk_create(pairings)    


