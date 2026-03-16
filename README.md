# AI Agent Resume Job Matcher

## Project Overview

Resume Job Matcher is an AI-powered web application that analyzes a user's resume and automatically finds relevant job opportunities on LinkedIn. The system extracts key skills, roles, and experience level from the uploaded resume and uses an intelligent browser automation agent to search for matching jobs.

This project demonstrates how Artificial Intelligence and automation can streamline the job search process by reducing manual effort and recommending relevant job postings based on a candidate’s profile.

---

## Key Features

• Upload resumes in PDF or DOCX format
• Automatic resume text extraction
• AI-powered resume analysis using Google Gemini
• Identification of core skills and potential job roles
• LinkedIn job search automation using an AI browser agent
• Display of top matching job opportunities
• Direct Apply button that redirects to LinkedIn job pages
• Interactive web interface built using Streamlit

---

## System Workflow

1. User uploads a resume (PDF or DOCX).
2. The application extracts text from the resume.
3. Google Gemini analyzes the resume to identify:

   * Profile summary
   * Core skills
   * Suggested job roles
   * Experience level
   * Industry focus
4. Based on the extracted information, the system constructs a LinkedIn job search query.
5. An automated browser agent navigates LinkedIn job listings.
6. The agent extracts the top job postings.
7. The application displays the best job matches in the UI.
8. Users can click "Apply Now" to open the LinkedIn job page.

---

## Technology Stack

Frontend
• Streamlit

Backend
• Python

Artificial Intelligence
• Google Gemini API

Automation Agent
• Browser-Use Agent

Libraries Used
• pdfplumber – PDF text extraction
• python-docx – DOCX resume parsing
• python-dotenv – environment variable management
• asyncio – asynchronous execution
• browser-use – browser automation agent

---


## Installation and Setup

### 1. Clone the repository

git clone https://github.com/ann-maria-anil/ai-job-agent.git

cd resume-job-matcher

---

### 2. Install dependencies

pip install -r requirements.txt

---

### 3. Create Environment File

Create a `.env` file in the project folder.

Add the following API keys:

GOOGLE_API_KEY=your_google_gemini_api_key
BROWSER_USE_API_KEY=your_browser_use_api_key

---

## Where to get API Keys

Google Gemini API
https://ai.google.dev/

Browser-Use API
https://browser-use.com/

---

### 4. Run the application

streamlit run app.py

The application will start locally and open in your browser.

---

## Example Use Case

A job seeker uploads their resume to the system. The AI analyzes the resume and identifies suitable roles such as Data Analyst, Business Analyst, or Software Engineer. The LinkedIn automation agent then searches for relevant job openings and displays the best matches along with direct application links.

---

## Conclusion

Resume Job Matcher simplifies the job search process by combining AI-powered resume analysis with automated job discovery. The system reduces manual effort and provides users with quick access to relevant job opportunities tailored to their profile.

---
