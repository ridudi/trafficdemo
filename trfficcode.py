import streamlit as st

st.title("Traffic Prediction Model – Stakeholder Solution")

traffic_data = [
    {"area": "Hitech City", "time": "9-10 AM", "vehicles": 1450, "speed": 12},
    {"area": "Ameerpet", "time": "6-7 PM", "vehicles": 1300, "speed": 15},
    {"area": "Kukatpally", "time": "11-12 PM", "vehicles": 600, "speed": 40}
]

def predict_congestion(vehicles, speed):
    if vehicles > 1000 and speed < 20:
        return "High"
    elif 700 <= vehicles <= 1000:
        return "Medium"
    else:
        return "Low"

def stakeholder_solution(congestion):
    if congestion == "High":
        return "Use alternate routes, deploy traffic police, increase public transport"
    elif congestion == "Medium":
        return "Monitor traffic, adjust signal timings"
    else:
        return "Normal traffic flow, no action needed"

st.subheader("Traffic Data Prediction")

for data in traffic_data:
    congestion = predict_congestion(data["vehicles"], data["speed"])
    solution = stakeholder_solution(congestion)

    st.write("📍 Area:", data["area"])
    st.write("⏰ Time Slot:", data["time"])
    st.write("🚦 Congestion:", congestion)
    st.write("✅ Suggested Solution:", solution)
    st.markdown("---")
