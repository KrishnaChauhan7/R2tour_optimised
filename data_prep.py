# data_prep.py

import numpy as np
import pandas as pd
from sklearn.utils import shuffle
from config import (
    EVGPS_CSV,
    ATTRACTIONS_CSV,
    WEATHER_CSV,
    VISIT_DISTANCE_THRESHOLD,
    RANDOM_STATE,
)

def load_raw_data():
    evgps = pd.read_csv(EVGPS_CSV)
    attractions = pd.read_csv(ATTRACTIONS_CSV)
    weather = pd.read_csv(WEATHER_CSV)
    return evgps, attractions, weather


def _approx_distance(lat1, lon1, lat2, lon2):
    """Very rough distance in degree space (good enough for synthetic)."""
    return np.sqrt((lat1 - lat2) ** 2 + (lon1 - lon2) ** 2)


def build_visits_dataset():
    evgps, attractions, weather = load_raw_data()

    # Consider only non-moving points as potential visits
    stops = evgps[evgps["is_moving"] == 0].copy()

    # Extract year and month for weather join
    stops["date"] = pd.to_datetime(stops["date"])
    stops["year"] = stops["date"].dt.year
    stops["month"] = stops["date"].dt.month

    attraction_coords = attractions[["attraction_id", "latitude", "longitude"]].copy()

    assigned_attractions = []
    for _, row in stops.iterrows():
        lat, lon = row["latitude"], row["longitude"]
        dists = _approx_distance(
            lat,
            lon,
            attraction_coords["latitude"].values,
            attraction_coords["longitude"].values,
        )
        min_idx = np.argmin(dists)
        min_dist = dists[min_idx]

        if min_dist <= VISIT_DISTANCE_THRESHOLD:
            assigned_attractions.append(attraction_coords.iloc[min_idx]["attraction_id"])
        else:
            assigned_attractions.append(None)

    stops["attraction_id"] = assigned_attractions

    # Keep only rows where we matched an attraction
    visits = stops.dropna(subset=["attraction_id"]).copy()

    # Join with attractions (for dominant profile info)
    visits = visits.merge(
        attractions[
            [
                "attraction_id",
                "name",
                "category",
                "city_region",
                "dominant_age_group",
                "dominant_companion",
                "dominant_tour_type",
            ]
        ],
        on="attraction_id",
        how="left",
    )

    # Join with weather on year+month
    visits = visits.merge(
        weather[["year", "month", "season", "avg_temp_c", "avg_precip_mm"]],
        on=["year", "month"],
        how="left",
    )

    # Simulate tourist profile
    visits["age_group"] = visits["dominant_age_group"]
    rng = np.random.default_rng(RANDOM_STATE)
    visits["sex"] = rng.choice(["Male", "Female"], size=len(visits))
    visits["companion"] = visits["dominant_companion"]
    visits["tour_type"] = visits["dominant_tour_type"]

    final_df = visits[
        [
            "age_group",
            "sex",
            "companion",
            "tour_type",
            "season",
            "avg_temp_c",
            "avg_precip_mm",
            "attraction_id",
        ]
    ].dropna()

    final_df = shuffle(final_df, random_state=RANDOM_STATE).reset_index(drop=True)
    return final_df


if __name__ == "__main__":
    df = build_visits_dataset()
    print(df.head())
    print("Final dataset shape:", df.shape)
