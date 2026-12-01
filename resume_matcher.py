import re
import math
from collections import Counter

# Common English stopwords to ignore during keyword extraction
STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "else", "when",
    "at", "by", "for", "with", "about", "against", "between", "into",
    "through", "during", "before", "after", "above", "below", "to", "from",
    "up", "down", "in", "out", "on", "off", "over", "under", "again",
    "further", "then", "once", "here", "there", "where", "why", "how",
    "all", "any", "both", "each", "few", "more", "most", "other", "some",
    "such", "no", "nor", "not", "only", "own", "same", "so", "than", "too",
    "very", "s", "t", "can", "will", "just", "don", "should", "now", "is",
    "are", "was", "were", "be", "been", "being", "have", "has", "had",
    "having", "do", "does", "did", "doing", "as", "of", "this", "that",
    "we", "you", "your", "our", "their", "role", "looking", "experience",
    "skills", "required", "preferred", "candidate", "work", "working", "team"
}

# Predefined technical skills dictionary for structured skill-gap extraction
TECH_SKILLS_DB = {
    "python", "java", "c", "c++", "javascript", "typescript", "html", "html5",
    "css", "css3", "react", "node.js", "nodejs", "express", "django", "flask",
    "sql", "mysql", "postgresql", "mongodb", "git", "github", "docker",
    "kubernetes", "aws", "azure", "gcp", "linux", "rest", "apis", "rest apis",
    "machine learning", "deep learning", "nlp", "data analysis", "pandas",
    "numpy", "scikit-learn", "tensorflow", "pytorch", "prompt engineering",
    "autocad", "excel", "power bi", "tableau", "agile", "scrum"
}

def clean_and_tokenize(text: str) -> list:
    """Lowercases text, removes punctuation, and filters out stopwords."""
    text = text.lower()
    tokens = re.findall(r"[a-z0-9\+\#\.]+", text)
    return [t for t in tokens if t not in STOPWORDS and len(t) > 1]

def extract_skills(text: str) -> set:
    """Extracts known technical skills from text using phrase and token matching."""
    text_lower = text.lower()
    found_skills = set()
    for skill in TECH_SKILLS_DB:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, text_lower):
            found_skills.add(skill)
    return found_skills

def compute_cosine_similarity(tokens1: list, tokens2: list) -> float:
    """Computes cosine similarity between two token lists."""
    vec1 = Counter(tokens1)
    vec2 = Counter(tokens2)
    intersection = set(vec1.keys()) & set(vec2.keys())
    numerator = sum(vec1[x] * vec2[x] for x in intersection)

    sum1 = sum(v ** 2 for v in vec1.values())
    sum2 = sum(v ** 2 for v in vec2.values())
    denominator = math.sqrt(sum1) * math.sqrt(sum2)

    if not denominator:
        return 0.0
    return float(numerator) / denominator

def evaluate_resume(resume_text: str, jd_text: str) -> dict:
    """
    Evaluates a candidate resume against a job description.
    Returns overall compatibility score, matched skills, missing skills, and recommendations.
    """
    resume_tokens = clean_and_tokenize(resume_text)
    jd_tokens = clean_and_tokenize(jd_text)

    semantic_score = compute_cosine_similarity(resume_tokens, jd_tokens) * 100

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched_skills = sorted(list(resume_skills & jd_skills))
    missing_skills = sorted(list(jd_skills - resume_skills))

    if jd_skills:
        skill_match_rate = (len(matched_skills) / len(jd_skills)) * 100
    else:
        skill_match_rate = semantic_score

    # Weighted compatibility score: 65% skill match + 35% overall semantic keyword similarity
    final_score = round((0.65 * skill_match_rate) + (0.35 * semantic_score), 2)

    return {
        "compatibility_score": final_score,
        "skill_match_rate": round(skill_match_rate, 2),
        "semantic_similarity": round(semantic_score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "shortlist_status": "Strong Match" if final_score >= 70 else ("Moderate Match" if final_score >= 45 else "Low Match")
    }

def main():
    print("=" * 60)
    print("       AI RESUME MATCH SCORING SYSTEM (CLI DEMO)")
    print("=" * 60)

    try:
        with open("sample_resume.txt", "r", encoding="utf-8") as f:
            resume_text = f.read()
        with open("sample_jd.txt", "r", encoding="utf-8") as f:
            jd_text = f.read()
    except FileNotFoundError:
        print("Sample files not found. Using built-in demo strings...")
        resume_text = "Python developer skilled in REST APIs, Git, GitHub, NLP, HTML5, CSS3, JavaScript, and Linux."
        jd_text = "Looking for a Python Backend & AI Engineer with experience in Python, REST APIs, NLP, Docker, AWS, and Git."

    result = evaluate_resume(resume_text, jd_text)

    print(f"\nOverall Compatibility Score : {result['compatibility_score']}%")
    print(f"Shortlist Recommendation    : {result['shortlist_status']}")
    print(f"Skill Match Rate            : {result['skill_match_rate']}%")
    print(f"Semantic Similarity Score   : {result['semantic_similarity']}%")
    print("-" * 60)
    print(f"Matched Skills ({len(result['matched_skills'])}): {', '.join(result['matched_skills']) or 'None'}")
    print(f"Missing Skills / Skill Gap ({len(result['missing_skills'])}): {', '.join(result['missing_skills']) or 'None'}")
    print("=" * 60)

if __name__ == "__main__":
    main()
