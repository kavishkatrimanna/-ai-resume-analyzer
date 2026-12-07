SECTION_NAMES = {
    "summary": [
        "summary",
        "professional summary",
        "profile"
    ],

    "objective": [
        "objective",
        "career objective",
        "career goal"
    ],

    "education": [
        "education",
        "academic background",
        "qualifications"
    ],

    "experience": [
        "experience",
        "work experience",
        "employment history",
        "professional experience"
    ],

    "projects": [
        "projects",
        "personal projects",
        "academic projects",
        "key projects"
    ],

    "skills": [
        "skills",
        "technical skills",
        "core skills",
        "key skills",
        "technical competencies"
    ],

    "certifications": [
        "certifications",
        "certificates",
        "professional certifications"
    ],

    "volunteer": [
        "volunteer experience",
        "volunteering",
        "volunteer work"
    ],

    "awards": [
        "awards",
        "honors",
        "honours",
        "achievements"
    ],

    "languages": [
        "languages",
        "language skills"
    ],

    "interests": [
        "interests",
        "hobbies",
        "activities"
    ],

    "additional": [
        "additional",
        "additional information"
    ]

}


def detect_section(line: str):
    """
    Determines whether a line represents a resume section heading.
    """

    normalized = line.strip().lower().rstrip(":")

    for section, names in SECTION_NAMES.items():

        for name in names:

            if normalized == name:
                return section

            if normalized.startswith(name + ":"):
                return section

    return None
def parse_sections(text: str):
    """
    Splits resume text into recognised sections.
    """

    sections = {"contact": []}

    current_section = "contact"

    inline_labels = {
        "languages": "languages",
        "interests": "interests"
    }

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Check for section headings
        detected_section = detect_section(line)

        if detected_section:
            current_section = detected_section

            if current_section not in sections:
                sections[current_section] = []

            continue

        # Handle inline labels such as Languages: and Interests:
        inline_found = False

        for label, section_name in inline_labels.items():

            pattern = rf"\b{label}\s*:\s*"

            match = re.search(pattern, line, re.IGNORECASE)

            if match:

                before_label = line[:match.start()].strip(" •")

                after_label = line[match.end():].strip()

                if before_label:
                    sections.setdefault(current_section, []).append(
                        before_label
                    )

                current_section = section_name

                sections.setdefault(current_section, []).append(
                    after_label
                )

                inline_found = True
                break

        if not inline_found:

            sections.setdefault(current_section, []).append(line)

    return sections