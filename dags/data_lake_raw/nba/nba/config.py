from nba_api.stats.endpoints import (
    commonallplayers,
    leaguedashplayerstats,
    leaguegamelog,
)

season = "2026-27"

endpoints = {
    "LeagueGameLog": {
        "class": leaguegamelog.LeagueGameLog,
        "params": {
            "season_type_all_star": "Regular Season",
            "player_or_team_abbreviation": "T",
        },
    },
    "CommonAllPlayers": {
        "class": commonallplayers.CommonAllPlayers,
        "params": {
            "is_only_current_season": 1,
        },
    },
    "LeagueDashPlayerStats": {
        "class": leaguedashplayerstats.LeagueDashPlayerStats,
        "params": {},
    },
}
