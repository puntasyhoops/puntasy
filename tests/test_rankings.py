import pandas as pd
import pytest
from src.rankings import calculate_z_score, calculate_percentage_z_score, calculate_category_z_scores, calculate_total_z_score, rank_players
from src.data_loader import load_player_data

def test_calculate_z_score():
    test = pd.Series([10, 20, 30])
    result = calculate_z_score(test)
    assert result.tolist() == [-1.0, 0.0, 1.0]

def test_zero_std():
    test = pd.Series([20, 20, 20])
    result = calculate_z_score(test)
    assert result.tolist() == [0.0, 0.0, 0.0]

def test_single_player():
    test = pd.Series([25])
    result = calculate_z_score(test)
    assert result.tolist() == [0.0]

def test_zero_attempts():
    test1 = pd.Series([0, 0, 0])
    test2 = pd.Series([0, 0, 0])
    result = calculate_percentage_z_score(test1, test2)
    assert result.tolist() == [0.0, 0.0, 0.0]

def test_percentage_z_score():
    test1 = pd.Series([4, 5, 6])
    test2 = pd.Series([10, 10, 10])
    result = calculate_percentage_z_score(test1, test2)
    assert result.tolist() == [-1.0, 0.0, 1.0]

def test_volume_adjustment():
    test1 = pd.Series([3, 12, 4])
    test2 = pd.Series([5, 20, 10])
    result = calculate_percentage_z_score(test1, test2)
    assert result.iloc[1] > result.iloc[0]

def test_turnover_adjustment():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    assert result["TO_Z"].iloc[0] < result["TO_Z"].iloc[1]

def test_total_z_score():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    result = calculate_total_z_score(result)
    assert result["TOTAL_Z"].iloc[0] == pytest.approx(1.923185, abs=0.000001)

def test_rank_players():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    result = calculate_total_z_score(result)
    result = rank_players(result)
    assert result["PLAYER"].tolist() == ["Player B", "Player C", "Player A", "Player E", "Player D"]
    assert result["RANK"].tolist() == [1, 2, 3, 4, 5]

def test_single_punt():
    data = pd.DataFrame({
        "PTS_Z": [1.0],
        "REB_Z": [1.0],
        "AST_Z": [1.0],
        "STL_Z": [1.0],
        "BLK_Z": [1.0],
        "3PM_Z": [1.0],
        "FG%_Z": [1.0],
        "FT%_Z": [1.0],
        "TO_Z": [-2.0],
    })

    result = calculate_total_z_score(data, ["TO"])
    assert result["TOTAL_Z"].iloc[0] == 8.0

def test_double_punt():
    data = pd.DataFrame({
        "PTS_Z": [1.0],
        "REB_Z": [1.0],
        "AST_Z": [1.0],
        "STL_Z": [1.0],
        "BLK_Z": [1.0],
        "3PM_Z": [1.0],
        "FG%_Z": [1.0],
        "FT%_Z": [-3.0],
        "TO_Z": [-2.0],
    })

    result = calculate_total_z_score(data, ["FT%", "TO"])
    assert result["TOTAL_Z"].iloc[0] == 7.0

def test_maximum_punt_categories():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    with pytest.raises(ValueError):
        calculate_total_z_score(result, ["PTS", "REB", "AST"])
       