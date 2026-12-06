from nba_api.stats.endpoints import leaguedashplayerstats

endpoint = leaguedashplayerstats.LeagueDashPlayerStats(
    season="2025-26", per_mode_detailed="Totals", timeout=60
)

data = endpoint.get_normalized_dict()

# data.keys()                                  # data set names
# len(data["LeagueDashPlayerStats"])           # number of rows
print(data["LeagueDashPlayerStats"][0])  # first row
