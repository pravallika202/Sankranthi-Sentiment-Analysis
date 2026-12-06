import os
import json
import streamlit as st
from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()
# Google Gemini Model Configuration

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Google Gemini API key not found. Check your .env file.")
    st.stop()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.2,
    google_api_key=api_key
)
# Test Gemini API Connection

if st.button("Test Gemini Connection"):
    try:
        response = llm.invoke(
            "Reply with: Gemini connection successful"
        )
        st.success("Gemini connected successfully!")
        st.write(response.content)

    except Exception as e:
        st.error(f"Gemini connection failed: {e}")

OUTPUT_DIR = Path("data")
OUTPUT_DIR.mkdir(exist_ok=True)

def create_sankranthi_report():

    report = {
        "festival": "Sankranthi",
        "year": 2027,
        "regions": [
            "Andhra Pradesh",
            "Telangana",
            "Tamil Nadu",
            "Karnataka",
            "Kerala"
        ],
        "analysis": {
            "cultural_activities": [],
            "business_trends": [],
            "harvest_impact": [],
            "shopping_trends": []
        },
        "generated_at": datetime.now().isoformat()
    }

    file_path = OUTPUT_DIR / "sankranthi_report.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("Sankranthi report created successfully!")
    print(f"Saved at: {file_path}")

# Streamlit User Interface

st.set_page_config(
    page_title="Sankranthi 2027 Sentiment Analysis",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 Sankranthi 2027")
st.subheader("Cultural, Business and Harvesting Sentiment Analysis")

st.write(
    "Analyze Sankranthi festival trends across "
    "five South Indian states."
)

if st.button("Generate Sankranthi Report"):
    create_sankranthi_report()

    file_path = OUTPUT_DIR / "sankranthi_report.json"

    with open(file_path, "r", encoding="utf-8") as file:
        report = json.load(file)

    st.success("Report generated successfully!")

    st.subheader("Generated Report")
    st.json(report)