# config.py

import os

# Base directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODELS_DIR = os.path.join(BASE_DIR, "models")

# File paths
EVGPS_CSV = os.path.join(DATA_DIR, "jeju_evgps_synthetic.csv")
ATTRACTIONS_CSV = os.path.join(DATA_DIR, "jeju_attractions_synthetic.csv")
WEATHER_CSV = os.path.join(DATA_DIR, "jeju_weather_synthetic.csv")

MODEL_PATH = os.path.join(MODELS_DIR, "r2tour_model.pkl")

# Visit detection threshold (~2 km-ish in degree space, ok for synthetic)
VISIT_DISTANCE_THRESHOLD = 0.02

# Random seed
RANDOM_STATE = 42
