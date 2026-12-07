import re


def analyze_education(education_lines):
    """
    Extracts structured education information
    from parsed resume education lines.
    """

    education_text = " ".join(education_lines)

    result = {
        "degrees": [],
        "fields": [],
        "gpa": None,
        "honors": []
    }

    degree_patterns = [
        (
            r"\bBachelor(?:'s)?\s+of\s+Science\s+in\s+([A-Za-z ]+)",
            "Bachelor of Science"
        ),
        (
            r"\bBachelor(?:'s)?\s+of\s+Arts\s+in\s+([A-Za-z ]+)",
            "Bachelor of Arts"
        ),
        (
            r"\bMaster(?:'s)?\s+of\s+Science\s+in\s+([A-Za-z ]+)",
            "Master of Science"
        ),
        (
            r"\bMaster(?:'s)?\s+of\s+Arts\s+in\s+([A-Za-z ]+)",
            "Master of Arts"
        )
    ]

    for pattern, degree in degree_patterns:

        matches = re.findall(
            pattern,
            education_text,
            re.IGNORECASE
        )

        for field in matches:

            field = field.strip()

            if degree not in result["degrees"]:
                result["degrees"].append(degree)

            if field not in result["fields"]:
                result["fields"].append(field)

    gpa_match = re.search(
        r"\bGPA\s*[:\-]?\s*(\d+(?:\.\d+)?)",
        education_text,
        re.IGNORECASE
    )

    if gpa_match:
        result["gpa"] = float(gpa_match.group(1))

    honor_keywords = [
        "Dean's List",
        "Dean’s List",
        "Honors",
        "Honours",
        "Distinction",
        "Magna Cum Laude",
        "Summa Cum Laude",
        "Cum Laude"
    ]

    for honor in honor_keywords:

        if honor.lower() in education_text.lower():

            if honor not in result["honors"]:
                result["honors"].append(honor)

    return result



def analyze_experience(experience_lines):
    """
    Extracts structured work experience information
    from different resume formats.
    """

    experiences = []
    current_experience = None
    pending_company = None

    date_pattern = re.compile(
        r"\b(?:Jan(?:uary)?\.?|Feb(?:ruary)?\.?|Mar(?:ch)?\.?|"
        r"Apr(?:il)?\.?|May|Jun(?:e)?\.?|Jul(?:y)?\.?|"
        r"Aug(?:ust)?\.?|Sep(?:tember)?\.?|Oct(?:ober)?\.?|"
        r"Nov(?:ember)?\.?|Dec(?:ember)?\.?)"
        r"\s+\d{4}\s*[-–]\s*"
        r"(?:present|"
        r"(?:Jan(?:uary)?\.?|Feb(?:ruary)?\.?|Mar(?:ch)?\.?|"
        r"Apr(?:il)?\.?|May|Jun(?:e)?\.?|Jul(?:y)?\.?|"
        r"Aug(?:ust)?\.?|Sep(?:tember)?\.?|Oct(?:ober)?\.?|"
        r"Nov(?:ember)?\.?|Dec(?:ember)?\.?)\s+\d{4})",
        re.IGNORECASE
    )

    lines = [
        line.strip()
        for line in experience_lines
        if line.strip()
    ]

    i = 0

    while i < len(lines):

        line = lines[i]

        cleaned_line = line.lstrip("-• ").strip()

        # Check whether this line contains employment dates
        date_match = date_pattern.search(cleaned_line)

        # Format: Role — Company, followed by dates
        if (
            i + 1 < len(lines)
            and date_pattern.fullmatch(lines[i + 1])
            and "—" in cleaned_line
        ):

            position, company = [
                part.strip()
                for part in cleaned_line.split("—", 1)
            ]

            current_experience = {
                "company": company,
                "position": position,
                "dates": lines[i + 1],
                "responsibilities": []
            }

            experiences.append(current_experience)

            i += 2
            continue

        # Format: Company, followed by dates
        if (
            i + 1 < len(lines)
            and date_pattern.fullmatch(lines[i + 1])
        ):

            current_experience = {
                "company": cleaned_line,
                "position": None,
                "dates": lines[i + 1],
                "responsibilities": []
            }

            experiences.append(current_experience)

            i += 2
            continue

        # Format: Company followed by position + dates
        if date_match:

            position = cleaned_line[:date_match.start()].strip()

            current_experience = {
                "company": pending_company,
                "position": position,
                "dates": date_match.group(0),
                "responsibilities": []
            }

            experiences.append(current_experience)

            pending_company = None

            i += 1
            continue

        # Collect responsibilities
        if current_experience is not None:

            current_experience["responsibilities"].append(
                cleaned_line
            )

        else:

            pending_company = cleaned_line

        i += 1

    return experiences