# Optimized AI Interview Preparation Assistant (with try/except)

import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
from PyPDF2 import PdfReader

st.set_page_config(page_title="AI Interview Preparation Assistant", page_icon="🚀", layout="wide")

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

st.title("🚀 AI Interview Preparation Assistant")

col1, col2, col3 = st.columns(3)

with col1:
    role = st.text_input("Job Role", "Java Developer")
    company = st.selectbox("Company", ["General","TCS","Infosys","Wipro","Accenture"])

with col2:
    level = st.selectbox("Experience", ["Fresher","1-3 Years","3-5 Years","5+ Years"])
    skill = st.selectbox("Skill", ["Java","Python","SQL","Machine Learning","Data Structures"])

with col3:
    difficulty = st.selectbox("Difficulty", ["Easy","Medium","Hard"])
    interview_type = st.selectbox("Interview Type", ["Technical","HR","Mixed","Coding Round"])

num_questions = st.slider("Number of Questions", 5, 25, 10)

uploaded_resume = st.file_uploader("Upload Resume PDF", type=["pdf"])

resume_text = ""
if uploaded_resume:
    reader = PdfReader(uploaded_resume)
    for page in reader.pages:
        txt = page.extract_text()
        if txt:
            resume_text += txt

b1, b2, b3, b4 = st.columns(4)

with b1:
    gen_questions = st.button("📚 Questions")

with b2:
    gen_tips = st.button("💡 Tips")

with b3:
    gen_roadmap = st.button("📅 Roadmap")

with b4:
    analyze_resume = st.button("📄 Resume")

if gen_questions:
    with st.spinner("Generating Questions..."):
        try:
            prompt = f'''
Generate {num_questions} interview questions.
Role:{role}
Company:{company}
Experience:{level}
Skill:{skill}
Difficulty:{difficulty}
Interview Type:{interview_type}
Include sample answers.
'''
            result = model.generate_content(prompt).text
            st.subheader("Interview Questions")
            st.markdown(result)
        except Exception as e:
            st.error(f"Gemini API Error: {e}")

if gen_tips:
    with st.spinner("Generating Tips..."):
        try:
            result = model.generate_content(
                f"Give 10 interview tips for {role} at {company}."
            ).text
            st.subheader("Interview Tips")
            st.markdown(result)
        except Exception as e:
            st.error(f"Gemini API Error: {e}")

if gen_roadmap:
    with st.spinner("Generating Roadmap..."):
        try:
            result = model.generate_content(
                f"Create a detailed 7-day preparation roadmap for {role}."
            ).text
            st.subheader("7-Day Roadmap")
            st.markdown(result)
        except Exception as e:
            st.error(f"Gemini API Error: {e}")

if analyze_resume:
    if not resume_text:
        st.warning("Please upload a resume.")
    else:
        with st.spinner("Analyzing Resume..."):
            try:
                result = model.generate_content(f'''
Analyze this resume and provide:
1. ATS Score
2. Strengths
3. Weaknesses
4. Missing Skills
5. Suggestions

Resume:
{resume_text}
''').text
                st.subheader("ATS Resume Analysis")
                st.markdown(result)
            except Exception as e:
                st.error(f"Gemini API Error: {e}")

st.markdown("---")
st.caption("Optimized Version with Error Handling")