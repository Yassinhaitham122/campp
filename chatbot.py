import streamlit as st
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def run():

    st.title("💼 AI Career Advisor")

    tech_skills = st.text_area("What are your technical skills?")
    soft_skills = st.text_area("What are your soft skills?")
    extra = st.text_area("Anything else you want to add? (optional)")

    if st.button("Analyze My Career 🚀"):

        if not tech_skills and not soft_skills:
            st.warning("Please enter at least some skills.")
            return

        prompt = f"""
You are a professional career advisor.

User data:
Technical skills: {tech_skills}
Soft skills: {soft_skills}
Extra info: {extra}

Instructions:
- Analyze the user profile.
- If they have technical skills → suggest tech careers.
- If they don't → suggest careers based on soft skills.
- Give 2-3 career options.
- Explain WHY each fits.
- Suggest skills to improve.
- Keep it simple and motivating.
"""

        with st.spinner("Analyzing your profile..."):
            response = client.models.generate_content(
                model="gemini-3-flash-preview",
                contents=prompt
            )

        st.subheader("🧠 Career Analysis")
        st.write(response.text)
        
run()        