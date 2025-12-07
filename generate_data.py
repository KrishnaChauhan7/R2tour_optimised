# generate_data.py

import os
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random

from config import DATA_DIR, EVGPS_CSV, ATTRACTIONS_CSV, WEATHER_CSV, RANDOM_STATE

def generate_evgps():
    np.random.seed(RANDOM_STATE)
    random.seed(RANDOM_STATE)

    num_vehicles = 52
    records_per_vehicle = 200  # 52 * 200 = 10400 rows

    vehicle_ids = [f"EV{str(i).zfill(3)}" for i in range(1, num_vehicles + 1)]

    start_date = datetime(2023, 1, 1, 8, 0, 0)
    time_step = timedelta(minutes=5)

    rows = []
    for vid in vehicle_ids:
        current_time = start_date
        # starting location in Jeju-ish range
        lat = 33.25 + np.random.rand() * 0.4
        lon = 126.3 + np.random.rand() * 0.6
        for _ in range(records_per_vehicle):
            is_moving = np.random.choice([0, 1], p=[0.3, 0.7])
            if is_moving:
                lat += np.random.randn() * 0.002
                lon += np.random.randn() * 0.002
                speed = abs(np.random.normal(40, 10))
            else:
                speed = 0.0

            rows.append(
                {
                    "vehicle_id": vid,
                    "timestamp": current_time.isoformat(),
                    "date": current_time.date().isoformat(),
                    "latitude": round(lat, 6),
                    "longitude": round(lon, 6),
                    "speed_kmh": round(speed, 2),
                    "is_moving": int(is_moving),
                }
            )
            current_time += time_step

    df = pd.DataFrame(rows)
    df.to_csv(EVGPS_CSV, index=False)
    print(f"EVGPS saved to {EVGPS_CSV}, shape = {df.shape}")


def generate_attractions():
    np.random.seed(RANDOM_STATE)
    random.seed(RANDOM_STATE)

    attraction_ids = [f"A{str(i).zfill(2)}" for i in range(1, 16)]
    names = [
        "Jeju Beachfront",
        "Hallasan Trail",
        "Seaside Market",
        "Stone Museum",
        "Lava Cave Park",
        "Jeju Folk Village",
        "Sunrise Peak Viewpoint",
        "Jeju Art Museum",
        "Harbor Shopping Street",
        "Citrus Orchard Tour",
        "Cliffside Cafe Street",
        "Coastal Cycling Route",
        "Jeju Aquarium",
        "Traditional Food Alley",
        "Skyline Lookout Point",
    ]
    categories = [
        "Beach",
        "Hiking",
        "Market",
        "Museum",
        "Park",
        "Cultural",
        "Viewpoint",
        "Museum",
        "Shopping",
        "Tour",
        "Cafe",
        "Activity",
        "Aquarium",
        "Food",
        "Viewpoint",
    ]

    base_lat, base_lon = 33.4, 126.55
    rows = []
    for i, aid in enumerate(attraction_ids):
        lat = base_lat + np.random.randn() * 0.05
        lon = base_lon + np.random.randn() * 0.05

        entry_fee = random.choice([0, 50, 100, 150, 200, 300])
        avg_food_cost = random.choice([150, 250, 350, 500, 700])
        total_cost = entry_fee + avg_food_cost
        price_level = 1 if total_cost < 300 else (2 if total_cost < 600 else 3)

        dominant_age = random.choice(["10s", "20s", "30s", "40s", "50s"])
        dominant_companion = random.choice(["Alone", "Friends", "Family", "Spouse", "Parents"])
        tour_type = random.choice(["Cultural", "Nature", "Shopping", "Leisure", "Adventure"])

        rows.append(
            {
                "attraction_id": aid,
                "name": names[i],
                "category": categories[i],
                "latitude": round(lat, 6),
                "longitude": round(lon, 6),
                "city_region": "Jeju",
                "entry_fee": entry_fee,
                "avg_food_cost": avg_food_cost,
                "price_level": price_level,
                "dominant_age_group": dominant_age,
                "dominant_companion": dominant_companion,
                "dominant_tour_type": tour_type,
            }
        )

    df = pd.DataFrame(rows)
    df.to_csv(ATTRACTIONS_CSV, index=False)
    print(f"Attractions saved to {ATTRACTIONS_CSV}, shape = {df.shape}")


def generate_weather():
    np.random.seed(RANDOM_STATE)

    months = list(range(1, 13))
    seasons = {
        1: "Winter",
        2: "Winter",
        3: "Spring",
        4: "Spring",
        5: "Spring",
        6: "Summer",
        7: "Summer",
        8: "Summer",
        9: "Autumn",
        10: "Autumn",
        11: "Autumn",
        12: "Winter",
    }

    rows = []
    for m in months:
        season = seasons[m]
        if season == "Winter":
            temp = np.random.uniform(4, 9)
            precip = np.random.uniform(30, 80)
        elif season == "Spring":
            temp = np.random.uniform(10, 18)
            precip = np.random.uniform(40, 120)
        elif season == "Summer":
            temp = np.random.uniform(22, 29)
            precip = np.random.uniform(100, 300)
        else:  # Autumn
            temp = np.random.uniform(14, 22)
            precip = np.random.uniform(50, 150)

        rows.append(
            {
                "year": 2023,
                "month": m,
                "season": season,
                "avg_temp_c": round(temp, 1),
                "avg_precip_mm": round(precip, 1),
            }
        )

    df = pd.DataFrame(rows)
    df.to_csv(WEATHER_CSV, index=False)
    print(f"Weather saved to {WEATHER_CSV}, shape = {df.shape}")


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    generate_evgps()
    generate_attractions()
    generate_weather()


if __name__ == "__main__":
    main()
