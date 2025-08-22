from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
import time, requests, re
SLEEPER = "https://api.sleeper.app/v1/players/nfl"#This is the API that will be used
_PLAYERS_CACHE = {"data": None, "ts": 0}
#This is the function that runs when the api/players/search runs
@api_view(["GET"])
def search_teams(request):
    return Response({"message":"Django is running!"})
#This is the function that runs when the api/teams/search runs
@api_view(["GET"])
def search_players(request):
    q = request.GET.get("q")
    r = requests.get(SLEEPER)
    players =[]
    output = {}
    for item in r.json().values():
        if q in item.get("full_name","").lower():
            players.append(item)
    output.update("")
    return Response({"message":players})
#This is the function that runs when the /api/ runs
@api_view(["GET"])
def api_root(request):
    r = requests.get(SLEEPER)
    return Response({"status":"ok", "player_count": len(r.json())})

