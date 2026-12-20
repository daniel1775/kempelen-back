from players.models import Player
from django.db import models


class MatchStatus(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name}"


class Round(models.Model):
    match_status = models.ForeignKey(
        MatchStatus, on_delete=models.CASCADE, null=True, related_name="rounds"
    )
    tournament = models.ForeignKey(
        "tournaments.Tournament",
        on_delete=models.CASCADE,
        null=True,
        related_name="rounds",
    )
    order = models.IntegerField()

    def __str__(self):
        return f"{self.match_status} | {self.tournament} | {self.order}"


class PlayerRound(models.Model):
    player_white = models.ForeignKey(
        Player, on_delete=models.CASCADE, null=True, related_name="player_rounds_white"
    )
    player_black = models.ForeignKey(
        Player, on_delete=models.CASCADE, null=True, related_name="player_rounds_black"
    )
    single_round = models.ForeignKey(
        Round, on_delete=models.CASCADE, null=True, related_name="player_rounds"
    )
    result = models.FloatField(null=True)

    def __str__(self):
        return f"{self.player_white} | {self.player_black} | {self.single_round} | {self.result}"
