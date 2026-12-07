def compare_skills(resume_skills, job_skills):
    """
    Compares skills found in a resume with skills required by a job.
    """

    resume_set = set(resume_skills)
    job_set = set(job_skills)

    matched_skills = sorted(resume_set.intersection(job_set))
    missing_skills = sorted(job_set - resume_set)

    if len(job_set) > 0:
        match_percentage = (len(matched_skills) / len(job_set)) * 100
    else:
        match_percentage = 0

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }

if __name__ == "__main__":

    resume_skills = [
        "python",
        "sql",
        "git",
        "docker",
        "fastapi"
    ]

    job_skills = [
        "python",
        "postgresql",
        "git",
        "docker",
        "aws",
        "fastapi",
        "react"
    ]

    result = compare_skills(resume_skills, job_skills)

    print("Matched skills:")
    for skill in result["matched_skills"]:
        print("-", skill)

    print("\nMissing skills:")
    for skill in result["missing_skills"]:
        print("-", skill)

    print("\nMatch percentage:")
    print(f"{result['match_percentage']}%")