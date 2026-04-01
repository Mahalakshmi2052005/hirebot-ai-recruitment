import os
import streamlit as st
import PyPDF2
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def analyze_resume(resume_text, job_description):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"""
            Analyze this resume against the job description.
            
            Resume: {resume_text}
            
            Job Description: {job_description}
            
            Give:
            1. Match Score (0-100)
            2. Key Strengths (3 points)
            3. Missing Skills (3 points)
            4. Shortlist Decision (Yes/No)
            5. Reason (2 lines)
            """
        }]
    )
    return response.choices[0].message.content

def generate_interview_questions(resume_text, job_description):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"""
            Generate 5 interview questions based on:
            Resume: {resume_text}
            Job Description: {job_description}
            
            Make questions specific and technical.
            """
        }]
    )
    return response.choices[0].message.content

# Streamlit UI
st.title("🤖 HireBot — Multi-Agent AI Recruitment Assistant")
st.subheader("Powered by Groq AI")

# Job Description Input
st.header("📋 Step 1: Enter Job Description")
job_description = st.text_area("Paste Job Description here", height=200)

# Resume Upload
st.header("📄 Step 2: Upload Resume (PDF)")
uploaded_file = st.file_uploader("Upload Resume", type="pdf")

if uploaded_file and job_description:
    resume_text = extract_text_from_pdf(uploaded_file)
    
    st.header("📊 Step 3: AI Analysis")
    
    if st.button("🔍 Analyze Resume"):
        with st.spinner("AI analyzing resume..."):
            analysis = analyze_resume(resume_text, job_description)
            st.markdown(analysis)
    
    if st.button("🎤 Generate Interview Questions"):
        with st.spinner("Generating questions..."):
            questions = generate_interview_questions(resume_text, job_description)
            st.markdown(questions)