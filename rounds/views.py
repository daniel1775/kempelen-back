from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from django.db.models import Q

from rounds.models import MatchStatus, PlayerRound
from rounds.serializers import MatchStatusSerializer, PlayerRoundSerializer


@api_view(["GET"])
def list_match_status(request):
    status = MatchStatus.objects.all()
    serializer = MatchStatusSerializer(status, many=True)

    return Response(serializer.data)

@api_view(["GET"])
def list_players_rounds(request: Request):
    round_id = request.query_params.get("round_id")
    player_id = request.query_params.get("player_id")

    if not round_id and not player_id:
        response = { 
            "message": "missing round_id or player_id in query params"
        }
        return Response(status=status.HTTP_400_BAD_REQUEST, data=response)

    if round_id:
        players_rounds = PlayerRound.objects.filter(single_round_id=round_id)

    if player_id:
        players_rounds = PlayerRound.objects.filter(
            Q(player_white_id=player_id) |
            Q(player_black_id=player_id)
        )

    serializer = PlayerRoundSerializer(players_rounds, many=True)

    return Response(status=status.HTTP_200_OK, data=serializer.data)

@api_view(["GET"])
def single_player_round(request: Request, id: int):
    try:
        player_round = PlayerRound.objects.get(id=id)
    except PlayerRound.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    serializer = PlayerRoundSerializer(player_round)

    return Response(status=status.HTTP_200_OK, data=serializer.data)

