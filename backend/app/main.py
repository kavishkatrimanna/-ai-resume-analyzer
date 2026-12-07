import io, os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
from pypdf.errors import PdfReadError
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from .models import Analysis
from .parser import clean_text, parse_sections, education, experience, projects
from .skills import extract, by_category
from .scoring import score, recommendations

Base.metadata.create_all(bind=engine)
app=FastAPI(title="AI Resume Analyzer API",version="1.0.0",
 description="PDF resume parsing and transparent job-skill matching.")
app.add_middleware(CORSMiddleware,allow_origins=os.getenv("CORS_ORIGINS","http://localhost:5173").split(","),
 allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
MAX_BYTES=int(os.getenv("MAX_UPLOAD_MB","5"))*1024*1024

@app.get("/api/health")
def health(): return {"status":"ok","service":"AI Resume Analyzer"}

@app.post("/api/analyze")
async def analyze(file:UploadFile=File(...),job_description:str=Form(...),db:Session=Depends(get_db)):
    if file.content_type!="application/pdf": raise HTTPException(400,"Please upload a PDF resume.")
    if not job_description.strip(): raise HTTPException(400,"Please enter a job description.")
    try:
        data=await file.read(MAX_BYTES+1)
        if not data: raise HTTPException(400,"The uploaded file is empty.")
        if len(data)>MAX_BYTES: raise HTTPException(413,f"PDF exceeds the {MAX_BYTES//1048576} MB limit.")
        pdf=PdfReader(io.BytesIO(data),strict=False)
        if not pdf.pages: raise HTTPException(400,"The PDF contains no pages.")
        text=clean_text("\n".join(p.extract_text() or "" for p in pdf.pages))
        if len(text)<30: raise HTTPException(422,"No readable text found. Scanned/image-only PDFs are not supported yet.")
        sections=parse_sections(text)
        skills=extract(text); job=extract(job_description)
        exp=experience(sections.get("experience",[])); proj=projects(sections.get("projects",[]))
        match=score(skills,job,exp,proj)
        result={"filename":file.filename or "resume.pdf","pages":len(pdf.pages),"sections":sections,
          "resume_skills":skills,"skills_by_category":by_category(text),"job_skills":job,
          "education":education(sections.get("education",[])),"experience":exp,"projects":proj,
          "matching":match,"recommendations":recommendations(match["missing_skills"],proj,exp),
          "score_note":"Heuristic indicator based on extracted content, not a validated hiring prediction."}
        row=Analysis(filename=result["filename"],result=result); db.add(row); db.commit(); db.refresh(row)
        result["analysis_id"]=row.id
        return result
    except HTTPException: raise
    except PdfReadError: raise HTTPException(400,"The PDF is invalid or corrupted.")
    except Exception as exc:
        db.rollback(); print(f"Analysis error: {exc}")
        raise HTTPException(500,"Unexpected error while analysing the resume.")
    finally: await file.close()

@app.get("/api/history")
def history(limit:int=10,db:Session=Depends(get_db)):
    rows=db.query(Analysis).order_by(Analysis.created_at.desc()).limit(max(1,min(limit,50))).all()
    return [{"id":r.id,"filename":r.filename,"created_at":r.created_at.isoformat(),
             "overall_score":r.result.get("matching",{}).get("overall_score",0)} for r in rows]

@app.get("/api/history/{analysis_id}")
def history_item(analysis_id:int,db:Session=Depends(get_db)):
    row=db.query(Analysis).filter(Analysis.id==analysis_id).first()
    if not row: raise HTTPException(404,"Analysis not found.")
    return {"analysis_id":row.id,**row.result}
