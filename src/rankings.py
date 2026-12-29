import pandas as pd
def calculate_z_score(column):
    std = column.std()
    if std == 0 or pd.isna(std):
        return column * 0
    return (column -column.mean())/std

def calculate_category_z_scores(data):
    categories = ["PTS", "REB", "AST", "STL", "BLK", "3PM"]
    for category in categories:
        z_score = calculate_z_score(data[category])
        data[category + "_Z"] = z_score

    TO_z_score = calculate_z_score(data["TO"]) * -1
    data["TO_Z"] = TO_z_score

    FG_z_score =calculate_percentage_z_score(data["FGM"], data["FGA"])
    data["FG%_Z"] = FG_z_score
    
    FT_z_score = calculate_percentage_z_score(data["FTM"], data["FTA"])
    data["FT%_Z"] = FT_z_score

    return data

def calculate_percentage_z_score(made, attempted):
    if attempted.sum() == 0:
        return made * 0
    baseline = made.sum()/attempted.sum() 
    impact = made-(attempted*baseline)

    return calculate_z_score(impact)

def calculate_total_z_score(data, punt_categories=None):
    if punt_categories is None:
        punt_categories = []

    if len(punt_categories) > 2:
        raise ValueError("A maximum of two punt categories is allowed.")
    
    z_columns = ["PTS_Z", "REB_Z", "AST_Z", "STL_Z", "BLK_Z", "3PM_Z", "TO_Z", "FG%_Z", "FT%_Z"]

    for punt_category in punt_categories:
        punt_name = punt_category + "_Z"
        z_columns.remove(punt_name)

    total_z = data[z_columns]
    total_z = total_z.sum(axis=1)
    data["TOTAL_Z"] = total_z

    return data

def rank_players(data):
    data = data.sort_values(by="TOTAL_Z", ascending =False).reset_index(drop=True)
    data["RANK"] = data.index + 1
    return data

