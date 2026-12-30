from src.data_loader import load_player_data
from src.rankings import calculate_category_z_scores
from src.punt_optimizer import evaluate_punt_builds, compare_player_rankings
from src.roster_analyzer import get_roster, calculate_roster_category_scores, calculate_roster_paz, rank_roster_categories, evaluate_roster_punt_builds
def main():
    data = load_player_data("data/players.csv")
    data = calculate_category_z_scores(data)
    rankings = evaluate_punt_builds(data)
    
    no_punt = rankings[()]
    print("\nNo Punt Rankings")
    print(no_punt[["RANK", "PLAYER", "TOTAL_Z"]])

    punt_to = rankings[("TO", )]
    print("\nPunt TO Rankings")
    print(punt_to[["RANK", "PLAYER", "TOTAL_Z"]])

    comparison = compare_player_rankings(rankings, "Player A")
    print("\nPlayer A - Top 5 Punt Builds")
    print(comparison.head(5))

    player_names = ["Player A", "Player C", "Player E"]
    roster = get_roster(data, player_names)
    category_scores = calculate_roster_category_scores(roster)
    print(category_scores)

    roster_paz = calculate_roster_paz(category_scores)
    roster_paz1 = calculate_roster_paz(category_scores, ["STL"])
    roster_paz2 = calculate_roster_paz(category_scores, ["STL", "FT%"])
    print(roster_paz)
    print(roster_paz1)
    print(roster_paz2)

    rank_categories = rank_roster_categories(category_scores)
    print(rank_categories)

    roster_builds = evaluate_roster_punt_builds(category_scores)
    print(roster_builds)
    print(roster_builds.shape)
    


if __name__ == "__main__":
    main()