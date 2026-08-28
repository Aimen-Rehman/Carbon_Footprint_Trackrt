import streamlit as st


# 1. EmissionEngine: Updated Database Schema
class EmissionEngine:
    def __init__(self):
        self.factors = {
            'Driving (km)': 0.12, 'Electricity (kWh)': 0.5, 'Plastic Waste (kg)': 0.05,
            'Water Usage (liters)': 0.001, 'Meat Consumption (meals)': 2.5,
            'Heating (gas units)': 0.2, 'Public Transport (km)': 0.03
        }

    def calculate_footprint(self, data):
        return {key: value * self.factors.get(key, 0) for key, value in data.items()}


# 2. FeedbackService: Logic for Warnings
class FeedbackService:
    @staticmethod
    def get_specific_feedback(impacts):
        worst_factor = max(impacts, key=impacts.get)
        if impacts[worst_factor] > 5:
            return f"⚠️ Warning: High impact from {worst_factor}! Please reduce it."
        return "Your habits are sustainable!"


# 3. Streamlit UI with Pop-up
@st.dialog("Analysis Report")
def show_results(score, feedback, color):
    st.markdown(f"### Total Carbon Impact: <span style='color:{color}'>{round(score, 2)} kg CO2</span>",
                unsafe_allow_html=True)
    st.warning(feedback)
    if score > 10:
        st.error("Action Required: Your impact is critical!")
    else:
        st.success("Safe Zone: Great progress!")


def main():
    st.set_page_config(page_title="GreenScore", layout="centered")
    st.title("🌱 GreenScore: Carbon Footprint Tracker for Daily Activities")

    st.subheader("Log your daily usage:")
    engine = EmissionEngine()
    data = {activity: st.number_input(f"{activity}:", min_value=0.0) for activity in engine.factors.keys()}

    if st.button("Analyze Impact"):
        impacts = engine.calculate_footprint(data)
        total_score = sum(impacts.values())
        color = "red" if total_score > 10 else "green"
        feedback = FeedbackService().get_specific_feedback(impacts) 

        show_results(total_score, feedback, color)


if __name__ == "__main__":
    main()
