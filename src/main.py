from src.data_loader import load_player_data
from src.rankings import calculate_category_z_scores
from src.punt_optimizer import evaluate_punt_builds, compare_player_rankings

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
    


if __name__ == "__main__":
    main()