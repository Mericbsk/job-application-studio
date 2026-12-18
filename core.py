"""Deterministic, evidence-based application preparation."""
import re

SKILLS = ("Python", "SQL", "Git", "Docker", "JavaScript", "TypeScript", "Java",
          "FastAPI", "React", "Ollama", "RAG", "Machine Learning", "AWS", "Azure",
          "German", "English", "Deutsch", "Englisch", "Kubernetes", "Excel")

def extract_skills(text):
    if not isinstance(text, str):
        raise ValueError("Text fields must be strings")
    return [s for s in SKILLS if re.search(r"(?<!\w)" + re.escape(s) + r"(?!\w)", text, re.I)]

def analyze(cv, job, language="English"):
    if not isinstance(cv, str) or not isinstance(job, str) or not cv.strip() or not job.strip():
        raise ValueError("Enter both CV and job description.")
    if language not in ("English", "Deutsch"):
        raise ValueError("Choose English or Deutsch.")
    cv_skills, job_skills = extract_skills(cv), extract_skills(job)
    matched = [s for s in job_skills if s in cv_skills]
    missing = [s for s in job_skills if s not in cv_skills]
    score = round(100 * len(matched) / len(job_skills)) if job_skills else None
    skills = ", ".join(matched)
    if language == "Deutsch":
        detail = f"Mein Lebenslauf nennt unter anderem {skills}." if matched else "Gerne erläutere ich meine bisherigen Erfahrungen in einem Gespräch."
        letter = f"Sehr geehrtes Recruiting-Team,\n\nich interessiere mich für die ausgeschriebene Position. {detail} Ich freue mich darauf, mehr über die Aufgaben zu erfahren.\n\nMit freundlichen Grüßen"
    else:
        detail = f"My CV lists experience with {skills}." if matched else "I would welcome the opportunity to discuss my experience."
        letter = f"Dear Hiring Team,\n\nI am interested in the advertised position. {detail} I would welcome a conversation about the role.\n\nKind regards"
    return {"score": score, "matched": matched, "missing": missing, "cv_skills": cv_skills, "letter": letter}
