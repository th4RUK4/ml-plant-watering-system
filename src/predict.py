"""Turn sensor readings into a moisture prediction and a watering decision."""
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "linear_model.joblib"


def load_bundle():
    return joblib.load(MODEL_PATH)


def make_features(moisture, moisture_1h, moisture_3h, moisture_6h,
                  soil_temp, ec, air_temp, air_humidity, hour):
    """Build the same features as the notebook, for one moment in time."""
    return pd.DataFrame([{
        "moisture": moisture,
        "moisture_change_1h": moisture - moisture_1h,
        "moisture_change_3h": moisture - moisture_3h,
        "moisture_change_6h": moisture - moisture_6h,
        "soil_temp": soil_temp,
        "ec": ec,
        "air_temp": air_temp,
        "air_humidity": air_humidity,
        "hour_sin": np.sin(2 * np.pi * hour / 24),
        "hour_cos": np.cos(2 * np.pi * hour / 24),
        "air_temp_x_air_humidity": air_temp * air_humidity,
        "moisture_x_air_temp": moisture * air_temp,
    }])


def decide(bundle, readings):
    """Return (predicted lowest moisture, True if we should water)."""
    features = make_features(**readings)
    prediction = float(bundle["model"].predict(features[bundle["features"]])[0])
    return prediction, prediction < bundle["limit"] + bundle["margin"]