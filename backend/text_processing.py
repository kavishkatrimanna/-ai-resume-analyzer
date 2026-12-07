import re


def clean_text(text: str) -> str:
    """
    Cleans raw text extracted from a resume PDF.
    """

    # Remove null bytes
    text = text.replace("\x00", " ")

    # Replace common PDF bullet artifacts
    text = text.replace("\x7f", "•")
    text = text.replace("\uf0b7", "•")

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove unwanted control characters
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", text)

    # Normalize spaces
    text = re.sub(r"[ \t]+", " ", text)

    # Normalize excessive blank lines
    text = re.sub(r"\n\s*\n+", "\n\n", text)

    return text.strip()
