from data_lake_raw.nba.static_lookups import config


def test_teams():
    teams = config.static_tables["teams"]()

    ids = set()
    for team in teams:
        ids.add(team["id"])

    assert len(teams) == 30  # 30 rows returned
    assert len(ids) == len(teams)  # 30 unique ids


def test_players():
    players = config.static_tables["players"]()

    ids = set()
    for player in players:
        ids.add(player["id"])

    assert len(ids) == len(players)  # all players have a unique id
