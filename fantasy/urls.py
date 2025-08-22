from django.urls import path
from . import views

urlpatterns = [
    path("",views.api_root),#This again goes to the root api/
    path("players/search",views.search_players),#This goes to the endpoint api/players/search
    path("teams/search",views.search_teams),#This goes to the endpoint api/teams/search
]
