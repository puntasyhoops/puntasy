import pandas as pd
import pytest

from src.roster_analyzer import (
    get_roster,
    calculate_roster_category_scores,
    calculate_roster_paz,
    rank_roster_categories,
    evaluate_roster_punt_builds
)

def test_get_roster():
    data = pd.DataFrame({
        "PLAYER": ["Player A", "Player B", "Player C"],
        "PTS": [20, 15, 25]
    })
    player_names = ["Player A", "Player C"]
    roster = get_roster(data, player_names)
    assert len(roster) == 2
    assert roster["PLAYER"].tolist() == player_names

def test_get_roster_missing_player():
    data = pd.DataFrame({
        "PLAYER": ["Player A", "Player B", "Player C"],
        "PTS": [20, 15, 25]
    })
    player_names = ["Player A", "Player D"]
    with pytest.raises(ValueError):
        get_roster(data, player_names)

def test_get_roster_duplicate_players():
    data = pd.DataFrame({
        "PLAYER": ["Player A", "Player B", "Player C"],
        "PTS": [20, 15, 25]
    })
    player_names = ["Player A", "Player A"]
    with pytest.raises(ValueError):
        get_roster(data, player_names)

def test_get_roster_original_unchanged():
    data = pd.DataFrame({
        "PLAYER": ["Player A", "Player B", "Player C"],
        "PTS": [20, 15, 25]
    })
    player_names = ["Player A", "Player C"]
    roster = get_roster(data, player_names)
    roster["PTS"] = 0
    assert data["PTS"].tolist() == [20, 15, 25]

def test_calculate_roster_category_scores():
    roster = pd.DataFrame({
        "PTS_Z": [1.0, 2.0],
        "REB_Z": [0.5, 1.5],
        "AST_Z": [-1.0, 0.5],
        "STL_Z": [1.0, 1.0],
        "BLK_Z": [0.0, 1.0],
        "3PM_Z": [0.5, 0.5],
        "TO_Z": [-1.0, -0.5],
        "FG%_Z": [1.0, -0.5],
        "FT%_Z": [-0.5, -0.5]
    })
    category_scores = calculate_roster_category_scores(roster)
    assert len(category_scores) == 9
    assert category_scores["PTS_Z"] == 3.0
    assert category_scores["REB_Z"] == 2.0
    assert category_scores["AST_Z"] == -0.5

def test_calculate_roster_paz_no_punt():
    category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
    paz = calculate_roster_paz(category_scores)
    assert paz == 6.5

def test_calculate_roster_paz_single_punt():
   category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
   paz = calculate_roster_paz(category_scores, ["TO"])
   assert paz == 8

def test_calculate_roster_paz_double_punt():
   category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
   paz = calculate_roster_paz(category_scores, ["TO", "FT%"])
   assert paz == 9

def test_calculate_roster_paz_max_punts():
   category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
   with pytest.raises(ValueError):
      calculate_roster_paz(category_scores, ["TO", "FT%", "AST"]) 

def test_calculate_roster_paz_original_unchanged():
   category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
   paz = calculate_roster_paz(category_scores, ["TO", "FT%"])
   assert len(category_scores) == 9
   assert category_scores["TO_Z"] == -1.5
   assert category_scores["FT%_Z"] == -1.0

def test_rank_roster_categories():
    category_scores = pd.Series({
        "PTS_Z": 1.0,
        "REB_Z": 3.0,
        "AST_Z": -2.0,
        "STL_Z": 2.0
    })
    ranked_categories = rank_roster_categories(category_scores)
    assert ranked_categories.tolist() == [3.0, 2.0, 1.0, -2.0]
    assert ranked_categories.index.tolist() == ["REB_Z", "STL_Z", "PTS_Z", "AST_Z"]

def test_evaluate_roster_punt_builds_count():
    category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
    builds = evaluate_roster_punt_builds(category_scores)
    assert builds.shape == (46, 3)

def test_evaluate_roster_punt_builds_distribution():
    category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
    builds = evaluate_roster_punt_builds(category_scores)
    counts = builds["CATEGORIES_REMAINING"].value_counts()
    assert counts[9] == 1
    assert counts[8] == 9
    assert counts[7] == 36

def test_evaluate_roster_punt_builds_sorting():
    category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
    builds = evaluate_roster_punt_builds(category_scores)
    assert builds["CATEGORIES_REMAINING"].is_monotonic_decreasing
    for remaining in [9, 8, 7]:
        group = builds[builds["CATEGORIES_REMAINING"] == remaining]
        assert group["PAZ"].is_monotonic_decreasing

def test_evaluate_roster_punt_builds_paz():
    category_scores = pd.Series({
        "PTS_Z": 3.0,
        "REB_Z": 2.0,
        "AST_Z": -0.5,
        "STL_Z": 2.0,
        "BLK_Z": 1.0,
        "3PM_Z": 1.0,
        "TO_Z": -1.5,
        "FG%_Z": 0.5,
        "FT%_Z": -1.0
    })
    builds = evaluate_roster_punt_builds(category_scores)
    assert builds["PAZ"].iloc[0] == 6.5
    assert builds["PAZ"].iloc[1] == 8.0
    assert builds["PAZ"].iloc[10] == 9.0

