from nba_api.stats.library import data
from nba_api.stats.static import players, teams

static_tables = {
    "players": players.get_players,
    "teams": teams.get_teams,
    "team_championship": data.teams,
}
