def score(resume_skills, job_skills, experiences, projects):
    a,b=set(resume_skills),set(job_skills)
    matched,missing=sorted(a&b),sorted(b-a)
    skill=100*len(matched)/len(b) if b else 0
    exp=min(100,len(experiences)*25); proj=min(100,len(projects)*25)
    edu=50 if experiences or projects else 0
    overall=round(skill*.60+exp*.20+edu*.10+proj*.10,2)
    return {"overall_score":overall,"match_percentage":round(skill,2),
      "matched_skills":matched,"missing_skills":missing,"job_skill_count":len(b),
      "score_breakdown":{"skills":round(skill*.60,2),"experience":round(exp*.20,2),
                         "education":round(edu*.10,2),"projects":round(proj*.10,2)}}

def recommendations(missing, projects, experiences):
    out=[]
    if missing: out.append("Prioritise learning and demonstrating these detected job skills: "+", ".join(missing[:8])+".")
    if not projects: out.append("Add relevant projects with technologies, your contribution and measurable outcomes.")
    else: out.append("Strengthen project bullets with measurable outcomes you can substantiate.")
    if not experiences: out.append("Include relevant internships, volunteering, freelance or team experience where applicable.")
    out.append("Tailor your summary and most relevant project bullets to this role. Do not claim skills you cannot discuss.")
    return out
