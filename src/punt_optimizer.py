from itertools import combinations
from src.rankings import calculate_total_z_score, rank_players
import pandas as pd

CATEGORIES = ["PTS", "REB", "AST", "STL", "BLK", "3PM", "TO", "FG%", "FT%"]

def generate_punt_builds():
    builds = []

    for i in range(0, 3):
        for build in combinations(CATEGORIES, i):
            builds.append(list(build))

    return builds

def evaluate_punt_builds(data):
        results = {}
        builds = generate_punt_builds()
        for build in builds:
            build_data = data.copy()
            build_data = calculate_total_z_score(build_data, build)
            build_data = rank_players(build_data)
            results[tuple(build)] = build_data
        return results

def compare_player_rankings(rankings, player_name):
     results = []
     no_punt = rankings[()]
     baseline_player = no_punt[no_punt["PLAYER"] == player_name]
     if baseline_player.empty:
          raise ValueError("Player not found")
     baseline_rank = baseline_player["RANK"].iloc[0]
     for build, ranked_data in rankings.items():
          player = ranked_data[ranked_data["PLAYER"] == player_name]
          current_rank = player["RANK"].iloc[0]
          paz = player["TOTAL_Z"].iloc[0]
          rank_improvement = baseline_rank - current_rank
          results.append({"PUNT_BUILD": build, "RANK": current_rank, "PAZ": paz, "RANK_IMPROVEMENT": rank_improvement})
     comparison = pd.DataFrame(results)
     comparison = comparison.sort_values(by="RANK_IMPROVEMENT", ascending=False)
     comparison = comparison.reset_index(drop=True)
     return comparison


       
