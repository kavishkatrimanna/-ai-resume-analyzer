from app.parser import clean_text,parse_sections,experience,projects
from app.skills import extract
from app.scoring import score

def test_pdf_bullet_cleanup():
    assert "•" in clean_text("A\x7fB")

def test_inline_labels():
    result=parse_sections("LANGUAGES\nEnglish, Sinhala • Interests: AI, Cloud")
    assert result["languages"]==["English, Sinhala"]
    assert result["interests"]==["AI, Cloud"]

def test_experience():
    result=experience(["Software Engineering Intern — Example Technology Solutions","June 2026 – Present",
                       "Built APIs using Python and FastAPI.","Used Git for version control."])
    assert result[0]["company"]=="Example Technology Solutions"
    assert result[0]["position"]=="Software Engineering Intern"
    assert len(result[0]["responsibilities"])==2

def test_projects():
    result=projects(["Resume Analyzer | Python, FastAPI, React","Built a matching tool."])
    assert result[0]["name"]=="Resume Analyzer"
    assert "FastAPI" in result[0]["technologies"]

def test_skills_and_match():
    assert extract("PostgreSQL, Python") == ["postgresql","python"]
    result=score(["python"],["python","react"],[],[])
    assert result["matched_skills"]==["python"]
    assert result["missing_skills"]==["react"]
    assert result["match_percentage"]==50
