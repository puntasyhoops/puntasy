from src.punt_optimizer import generate_punt_builds, evaluate_punt_builds
from src.data_loader import load_player_data
from src.rankings import calculate_category_z_scores
from src.punt_optimizer import generate_punt_builds, evaluate_punt_builds, compare_player_rankings
import pytest
import pandas as pd

def test_total_punt_builds():
    result = generate_punt_builds()
    assert len(result) == 46

def test_punt_build_distribution():
    result = generate_punt_builds()

    no_punt = 0
    single_punt = 0
    double_punt = 0

    for build in result:
        if len(build) == 0:
            no_punt += 1
        elif len(build) == 1:
            single_punt += 1
        elif len(build) == 2:
            double_punt += 1

    assert no_punt == 1 
    assert single_punt == 9 
    assert double_punt == 36

def test_unique_punt_builds():
    result = generate_punt_builds()

def test_evaluate_punt_builds():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    rankings = evaluate_punt_builds(result)
    assert len(rankings) == 46

def test_punt_build_player_count():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    rankings = evaluate_punt_builds(result)
    for ranked_data in rankings.values():
        assert len(ranked_data) == len(data)

def test_punt_build_ranking_order():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    rankings = evaluate_punt_builds(result)
    for ranked_data in rankings.values():
        assert ranked_data["TOTAL_Z"].is_monotonic_decreasing

def test_punt_adjusted_scores():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    rankings = evaluate_punt_builds(result)
    no_punt = rankings[()]
    punt_to = rankings["TO",]
    no_punt = no_punt.set_index("PLAYER")
    punt_to = punt_to.set_index("PLAYER")
    expected = no_punt["TOTAL_Z"] - no_punt["TO_Z"]
    actual = punt_to["TOTAL_Z"]
    expected = expected.sort_index()
    actual = actual.sort_index()
    pd.testing.assert_series_equal(expected, actual, check_exact=False, check_names=False)

def test_original_data_unchanged():
    data = load_player_data("data/players.csv")
    result = calculate_category_z_scores(data)
    original = result.copy()
    evaluate_punt_builds(result)
    pd.testing.assert_frame_equal(original, result)

def test_compare_player_rankings():
    data = load_player_data("data/players.csv")
    data = calculate_category_z_scores(data)
    result = evaluate_punt_builds(data)
    compare = compare_player_rankings(result, "Player A")
    assert len(compare) == 46

def test_player_comparison_order():
    data = load_player_data("data/players.csv")
    data = calculate_category_z_scores(data)
    result = evaluate_punt_builds(data)
    compare = compare_player_rankings(result, "Player A")
    assert compare["RANK_IMPROVEMENT"].is_monotonic_decreasing

def test_rank_improvement_calculation():
    data = load_player_data("data/players.csv")
    data = calculate_category_z_scores(data)
    result = evaluate_punt_builds(data)
    compare = compare_player_rankings(result, "Player A")
    no_punt = result[()]
    player = no_punt[no_punt["PLAYER"] == "Player A"] 
    baseline_rank = player["RANK"].iloc[0]
    expected = baseline_rank - compare["RANK"]
    actual = compare["RANK_IMPROVEMENT"]
    pd.testing.assert_series_equal(expected, actual, check_names=False)

def test_player_not_found():
    data = load_player_data("data/players.csv")
    data = calculate_category_z_scores(data)
    result = evaluate_punt_builds(data)
    with pytest.raises(ValueError):
        compare_player_rankings(result, "Unknown Player")