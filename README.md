# AI Resume Match Scoring System

An automated resume evaluation module built in Python that analyzes candidate profiles against job descriptions (JDs) to compute structured compatibility scores, keyword similarity, and actionable skill-gap insights.

## Features
- **Keyword & Stopword Preprocessing:** Cleans and tokenizes unstructured resume and job description text.
- **Technical Skill Extraction:** Identifies domain-specific technical skills across programming languages, frameworks, and tools.
- **Cosine Similarity Engine:** Computes vector-based semantic overlap between candidate profiles and job requirements.
- **Skill-Gap Analysis:** Highlights matched competencies alongside missing skills to streamline candidate shortlisting workflows.

## Project Structure
```text
AI-Resume-Match-Scoring-System/
├── resume_matcher.py      # Core NLP matching, scoring & skill extraction engine
├── sample_resume.txt      # Sample candidate resume input
├── sample_jd.txt          # Sample job description input
└── README.md              # Project documentation
```

## How to Run
1. Ensure Python 3.8+ is installed on your machine.
2. Clone the repository:
   ```bash
   git clone https://github.com/atharkhan2050/AI-Resume-Match-Scoring-System.git
   cd AI-Resume-Match-Scoring-System
   ```
3. Run the evaluation script:
   ```bash
   python resume_matcher.py
   ```
