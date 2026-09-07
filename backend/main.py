from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import PdfReader
import io

app = FastAPI(
    title="AI Resume Analyzer",
    description="AI-powered resume and job description analysis",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "AI Resume Analyzer API is running"
    }


@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    # Check that the uploaded file is a PDF
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    # Read the uploaded file
    contents = await file.read()

    # Read the PDF
    pdf = PdfReader(io.BytesIO(contents))

    # Extract text from every page
    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return {
        "filename": file.filename,
        "pages": len(pdf.pages),
        "text": text
    }