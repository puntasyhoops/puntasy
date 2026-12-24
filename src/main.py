from rankings import calculate_category_z_scores, calculate_total_z_score, rank_players
from data_loader import load_player_data

def main():
    data = load_player_data("data/players.csv")
    data = calculate_category_z_scores(data)
    data = calculate_total_z_score(data)
    data = rank_players(data)

    print(data[["RANK", "PLAYER", "TOTAL_Z"]])
    print(data.shape)

if __name__ == "__main__":
    main()