import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from utils import extract_text

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("1. AI Resume Analyzer")
st.write("An AI-powered application that analyzes resumes, calculates ATS score, identifies skill gaps, and provides smart suggestions.")

uploaded_file = st.file_uploader("Upload Resume (PDF/DOCX)", type=["pdf", "docx"])
job_description = st.text_area("Paste Target Job Description")

if uploaded_file and job_description and st.button("Analyze Resume"):
    with st.spinner("Analyzing resume..."):
        resume_text = extract_text(uploaded_file)
        
        llm = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=groq_api_key)
        
        prompt = PromptTemplate(
            input_variables=["resume_text", "job_description"],
            template="""
            You are an advanced ATS and resume analyzer. Analyze the following resume against the provided job description.
            
            Resume:
            {resume_text}
            
            Job Description:
            {job_description}
            
            Provide the output in the following format:
            - ATS Score (0-100 integer)
            - Matched Skills (comma-separated list)
            - Missing Skills (comma-separated list)
            - Improvement Suggestions (bullet points)
            - Interview Questions (5 role-specific questions)
            """
        )
        
        chain = prompt | llm
        response = chain.invoke({"resume_text": resume_text, "job_description": job_description})
        
        st.subheader("Analysis Results")
        st.markdown(response.content)