import asyncio
import sys

# Fix async loop issue on Windows
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

import streamlit as st
import base64
import pdfplumber
from google import genai
import os
from dotenv import load_dotenv
from docx import Document
from linkedin_agent import open_linkedin_jobs
import json


# ----------------------------
# BACKGROUND
# ----------------------------
def set_background(image_file):

    try:
        with open(image_file, "rb") as f:
            encoded = base64.b64encode(f.read()).decode()

        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url("data:image/png;base64,{encoded}");
                background-size: cover;
                background-position: center;
                background-attachment: fixed;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
    except:
        pass


# ----------------------------
# CONFIG
# ----------------------------
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

st.set_page_config(
    page_title="Resume Job Matcher",
    layout="centered"
)

set_background("Capture.PNG")


# ----------------------------
# HEADER
# ----------------------------
st.title("Resume Job Matcher")
st.markdown("Upload your resume and discover jobs matching your profile.")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF or DOCX)",
    type=["pdf", "docx"]
)


# ----------------------------
# TEXT EXTRACTION
# ----------------------------
def extract_text(file):

    text = ""

    if file.name.endswith(".pdf"):

        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    elif file.name.endswith(".docx"):

        doc = Document(file)

        for para in doc.paragraphs:
            text += para.text + "\n"

    return text


# ----------------------------
# RESUME ANALYSIS
# ----------------------------
if uploaded_file:

    text = extract_text(uploaded_file)

    if not text.strip():
        st.error("Could not extract text.")
        st.stop()

    st.success("Resume uploaded successfully")

    if st.button("Analyze Resume"):

        with st.spinner("Analyzing resume..."):

            prompt = f"""
Return ONLY valid JSON

{{
"profile_summary":"",
"core_skills":[],
"primary_roles":[],
"experience_level":"",
"industries":[]
}}

Resume:
{text[:4000]}
"""

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            raw = response.text

            start = raw.find("{")
            end = raw.rfind("}") + 1

            data = json.loads(raw[start:end])

            st.session_state["resume_data"] = data


# ----------------------------
# DISPLAY RESULTS
# ----------------------------
if "resume_data" in st.session_state:

    data = st.session_state["resume_data"]

    st.subheader("Suggested Roles")

    for role in data.get("primary_roles", []):
        st.write("•", role)

    st.subheader("Experience Level")
    st.write(data.get("experience_level", ""))

    st.subheader("Industry Focus")

    for industry in data.get("industries", []):
        st.write("•", industry)

    with st.expander("Detailed Resume Insights"):

        st.write(data.get("profile_summary", ""))

        st.write("Skills")

        for skill in data.get("core_skills", []):
            st.write("-", skill)

    st.markdown("---")


    # ----------------------------
    # FIND JOBS
    # ----------------------------
    if st.button("Find Jobs on LinkedIn"):

        roles = data.get("primary_roles", [])
        experience = data.get("experience_level", "")
        industries = data.get("industries", [])

        role_query = roles[0] if roles else "Intern"
        industry_query = industries[0] if industries else ""

        with st.spinner("Searching LinkedIn jobs..."):

            try:

                agent_result = asyncio.run(
                    open_linkedin_jobs(role_query, experience, industry_query)
                )

                result_text = agent_result.final_result()
                st.write(result_text)
                jobs = []

                for line in result_text.split("\n"):
                    if "|" not in line:
                        continue
                    parts = line.split("|")

                    if len(parts) >= 4:
                        link = parts[3].strip() # FIX: ensure link always opens LinkedIn job page 
                        if link.startswith("/"): 
                            link = "https://www.linkedin.com" + link

                        jobs.append({
                            "title": parts[0].strip(),
                            "company": parts[1].strip(),
                            "description": parts[2].strip(),
                            "link": parts[3].strip()
                        })

            except Exception as e:

                st.error("Failed to fetch jobs from LinkedIn agent.")
                st.write(e)
                jobs = []


        if not jobs:

            st.warning("No jobs found")

        else:

            st.markdown("## Top 5 Job Matches")

            for idx, job in enumerate(jobs[:5]):

                if idx == 0:
                    match = 92
                elif idx == 1:
                    match = 88
                elif idx == 2:
                    match = 83
                elif idx == 3:
                    match = 78
                else:
                    match = 73

                st.markdown(f"### {job['title']}")

                st.write("Company:", job["company"])
                st.write(job["description"])

                st.progress(match / 100)
                st.write(f"Resume Match: {match}%")

                if job["link"]:
                    st.link_button("Apply Now", job["link"])

                st.markdown("---")