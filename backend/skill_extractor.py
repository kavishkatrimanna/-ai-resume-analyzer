import re
SKILL_CATEGORIES = {

    "programming": [
        "python",
        "java",
        "c++",
        "c#",
        "javascript",
        "typescript",
        "kotlin",
        "swift",
        "go",
        "rust",
        "php",
        "ruby"
    ],

    "web": [
        "html",
        "css",
        "react",
        "next.js",
        "node.js",
        "express.js",
        "angular",
        "vue.js",
        "fastapi",
        "django",
        "flask",
        "rest api",
        "graphql"
    ],

    "databases": [
        "sql",
        "mysql",
        "postgresql",
        "mongodb",
        "sqlite",
        "redis",
        "oracle",
        "firebase"
    ],

    "ai_ml": [
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "natural language processing",
        "computer vision",
        "tensorflow",
        "pytorch",
        "scikit-learn",
        "pandas",
        "numpy",
        "opencv"
    ],

    "cloud": [
        "aws",
        "azure",
        "google cloud",
        "gcp"
    ],

    "devops": [
        "docker",
        "kubernetes",
        "jenkins",
        "ci/cd",
        "github actions",
        "terraform"
    ],

    "tools": [
        "git",
        "github",
        "gitlab",
        "jira",
        "postman",
        "linux",
        "visual studio code",
        "vs code"
    ],

    "data": [
        "data science",
        "data analysis",
        "data visualization",
        "power bi",
        "tableau",
        "excel"
    ],

    "design": [
        "figma",
        "adobe photoshop",
        "adobe illustrator",
        "adobe xd",
        "ui design",
        "ux design"
    ],

    "methodologies": [
        "agile",
        "scrum",
        "kanban",
        "waterfall",
        "uml"
    ]
}


def extract_skills(text: str):
    """
    Finds recognised skills in a piece of text.
    """

    text_lower = text.lower()

    found_skills = []

    for category, skills in SKILL_CATEGORIES.items():

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

            if re.search(pattern, text_lower):
                found_skills.append(skill)

    return sorted(set(found_skills))

def extract_skills_by_category(text: str):
    """
    Finds recognised skills and groups them by category.
    """

    text_lower = text.lower()

    categorized_skills = {}

    for category, skills in SKILL_CATEGORIES.items():

        found_skills = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

            if re.search(pattern, text_lower):
                found_skills.append(skill)

        if found_skills:
            categorized_skills[category] = sorted(set(found_skills))

    return categorized_skills