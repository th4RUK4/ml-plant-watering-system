"""Smart plant watering demo. Run from the project folder: streamlit run app/app.py"""
import sys
from pathlib import Path

import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))
from predict import decide, load_bundle

st.set_page_config(page_title="Smart Plant Watering", page_icon="🌱")
st.title("🌱 Smart Plant Watering")
st.write("Predicts the lowest soil moisture in the next 6 hours.")

bundle = load_bundle()
water_below = bundle["limit"] + bundle["margin"]

left, right = st.columns(2)
with left:
    st.subheader("Soil")
    moisture = st.number_input("Moisture now (%)", 5.0, 60.0, 26.0, 0.1)
    moisture_1h = st.number_input("Moisture 1 hour ago (%)", 5.0, 60.0, 26.3, 0.1)
    moisture_3h = st.number_input("Moisture 3 hours ago (%)", 5.0, 60.0, 26.9, 0.1)
    moisture_6h = st.number_input("Moisture 6 hours ago (%)", 5.0, 60.0, 27.8, 0.1)
    soil_temp = st.number_input("Soil temperature (°C)", 10.0, 40.0, 24.5, 0.1)
    ec = 0.0
    if "ec" in bundle["features"]:
        ec = st.number_input("Electrical conductivity (EC)", 0.0, 5000.0, 400.0, 10.0)
with right:
    st.subheader("Air")
    air_temp = st.number_input("Air temperature (°C)", 5.0, 45.0, 28.0, 0.1)
    air_humidity = st.number_input("Air humidity (%)", 0.0, 100.0, 60.0, 1.0)
    hour = st.slider("Hour of the day", 0, 23, 14)

prediction, water = decide(bundle, {
    "moisture": moisture, "moisture_1h": moisture_1h, "moisture_3h": moisture_3h,
    "moisture_6h": moisture_6h, "soil_temp": soil_temp, "ec": ec,
    "air_temp": air_temp, "air_humidity": air_humidity, "hour": hour,
})

st.divider()
a, b = st.columns(2)
a.metric("Predicted lowest moisture", f"{prediction:.1f}%", f"{prediction - moisture:.1f} from now")
b.metric("Water when below", f"{water_below:.1f}%")
if water:
    st.error("💧 WATER: the soil is dry or will be dry soon. Valve ON.")
else:
    st.success("✅ DON'T WATER: the soil should stay moist enough. Valve OFF.")

st.caption("Trained on tomato plants in Parma, Italy. It may be less accurate for other "
           "plants, soils and climates.")