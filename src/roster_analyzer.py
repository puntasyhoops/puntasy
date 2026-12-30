import pandas as pd
from src.punt_optimizer import generate_punt_builds
def get_roster(data, player_names):
    roster = data[data["PLAYER"].isin(player_names)]
    if len(roster) != len(player_names):
        raise ValueError("Invalid roster: missing or duplicate players")
    return roster.copy()

def calculate_roster_category_scores(roster):
    z_columns = ["PTS_Z", "REB_Z", "AST_Z", "STL_Z", "BLK_Z", "3PM_Z", "TO_Z", "FG%_Z", "FT%_Z"]
    result = roster[z_columns].sum(axis=0)
    return result

def calculate_roster_paz(category_scores, punt_categories=None):
    if punt_categories is None:
        punt_categories = []
    if len(punt_categories) > 2:
        raise ValueError("No more than 2 punts")
    for punt_category in punt_categories:
        category_scores = category_scores.drop(punt_category + "_Z")
    return category_scores.sum()

def rank_roster_categories(category_scores):
    return category_scores.sort_values(ascending=False)

def evaluate_roster_punt_builds(category_scores):
    results = []
    builds = generate_punt_builds()
    for build in builds:
        paz = calculate_roster_paz(category_scores, build)
        results.append({"PUNT_BUILD": tuple(build), "PAZ": paz, "CATEGORIES_REMAINING": 9 - len(build) })
    comparison = pd.DataFrame(results)
    comparison = comparison.sort_values(by=["CATEGORIES_REMAINING", "PAZ"], ascending=False)
    comparison = comparison.reset_index(drop=True)
    return comparison