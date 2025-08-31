import streamlit as st
import requests
import json

st.set_page_config(page_title="MediAssist AI", page_icon="🩺")
st.title("MediAssist AI 🩺 — Patient Triage Assistant")

# Add some context about the app
st.markdown("""
This AI assistant helps triage patients based on their symptoms.
Please describe your symptoms in detail below.
""")

# Create a text area for symptom input
symptom = st.text_area("Describe your symptoms:", "", height=150)

if st.button("Get Triage Result"):
    if symptom.strip():
        try:
            # Call the FastAPI backend
            response = requests.post(
                "http://localhost:8000/triage/",
                json={"symptoms": symptom}
            )
            result = response.json()
            
            # Display the triage category with appropriate emoji
            category = result["category"]
            emoji_map = {
                "Emergency": "🚨",
                "General Consultation": "👨‍⚕️",
                "Pharmacy": "💊",
                "Follow-up": "📋"
            }
            emoji = emoji_map.get(category, "")
            
            st.success(f"Triage Suggestion: {emoji} {category}")
            st.progress(result["confidence"])
            st.info(f"Confidence: {result['confidence']:.2%}")
            st.write("Doctor's Note:")
            st.text(result["summary"])
            
        except Exception as e:
            st.error("Error connecting to the triage service. Please try again.")
