import re

SECTIONS = {
 "summary":["professional summary","summary","profile","objective","career objective"],
 "education":["education","academic background","qualifications"],
 "skills":["technical skills","skills","core skills","key skills"],
 "projects":["projects","personal projects","academic projects"],
 "experience":["professional experience","work experience","employment history","experience"],
 "certifications":["certifications","certificates","professional certifications"],
 "languages":["languages","language skills"], "interests":["interests","hobbies"],
 "additional":["additional","additional information"], "awards":["awards","honors","honours"]
}
def clean_text(text):
    text=text.replace("\x00"," ").replace("\x7f","•").replace("\uf0b7","•")
    text=text.replace("\r\n","\n").replace("\r","\n")
    text=re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]"," ",text)
    text=re.sub(r"[ \t]+"," ",text)
    return re.sub(r"\n{3,}","\n\n",text).strip()

def parse_sections(text):
    out={"contact":[]}; current="contact"
    for raw in text.splitlines():
        line=raw.strip()
        if not line: continue
        heading=next((key for key,names in SECTIONS.items() if line.lower().rstrip(":") in names),None)
        if heading:
            current=heading; out.setdefault(current,[]); continue
        matches=list(re.finditer(r"\b(languages|interests)\s*:\s*",line,re.I))
        if matches:
            cursor=0
            for i,m in enumerate(matches):
                before=line[cursor:m.start()].strip(" •")
                if before: out.setdefault(current,[]).append(before)
                current=m.group(1).lower(); out.setdefault(current,[])
                end=matches[i+1].start() if i+1<len(matches) else len(line)
                value=line[m.end():end].strip(" •")
                if value: out[current].append(value)
                cursor=end
        else: out.setdefault(current,[]).append(line)
    return out

def education(lines):
    text=" ".join(lines)
    patterns=[(r"\bBachelor(?:'s)? of Science in ([A-Za-z &/-]+)","Bachelor of Science"),
              (r"\bBachelor(?:'s)? of Arts in ([A-Za-z &/-]+)","Bachelor of Arts"),
              (r"\bMaster(?:'s)? of Science in ([A-Za-z &/-]+)","Master of Science")]
    degrees=[]; fields=[]
    for pattern,degree in patterns:
        for field in re.findall(pattern,text,re.I):
            field=field.strip(" ,.-")
            if degree not in degrees: degrees.append(degree)
            if field and field not in fields: fields.append(field)
    gpa=re.search(r"\b(?:GPA|CGPA)\s*[:\-]?\s*(\d+(?:\.\d+)?)",text,re.I)
    year=re.search(r"(?:expected graduation|graduation)\s*[:\-]?\s*((?:19|20)\d{2})",text,re.I)
    return {"degrees":degrees,"fields":fields,"gpa":float(gpa.group(1)) if gpa else None,"graduation_year":int(year.group(1)) if year else None}

DATE=re.compile(r"\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?\s+\d{4}\s*[-–]\s*(?:Present|Current|(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?\s+\d{4})",re.I)
def strip_bullet(s): return re.sub(r"^[\s•▪◦\-*]+","",s).strip()

def experience(lines):
    rows=[]; current=None; pending=None
    for raw in lines:
        line=strip_bullet(raw)
        if not line: continue
        m=DATE.search(line)
        if m:
            before=line[:m.start()].strip(" ,—–-")
            if current is not None and current["dates"] is None:
                # The role/company heading was found on the previous line.
                current["dates"] = m.group()
                if before and not current["position"]:
                    current["position"] = before
            else:
                if "—" in before:
                    position,company=[x.strip() for x in before.split("—",1)]
                elif pending:
                    position,company=before or None,pending
                else:
                    position,company=before or None,None
                current={"company":company,"position":position,"dates":m.group(),"responsibilities":[]}
                rows.append(current)
            pending=None
        elif current is None:
            if "—" in line:
                position,company=[x.strip() for x in line.split("—",1)]
                current={"company":company,"position":position,"dates":None,"responsibilities":[]}
                rows.append(current)
            else: pending=line
        elif current["dates"] is None and not current["responsibilities"]:
            if "—" in line:
                current["position"],current["company"]=[x.strip() for x in line.split("—",1)]
            else: current["company"]=line
        else: current["responsibilities"].append(line)
    return [r for r in rows if r["dates"] or r["responsibilities"]]

def projects(lines):
    rows=[]; current=None
    for raw in lines:
        line=strip_bullet(raw)
        if not line: continue
        if "|" in line and len(line.split("|",1)[0])<90:
            name,stack=[x.strip() for x in line.split("|",1)]
            current={"name":name,"technologies":[x.strip() for x in re.split(r"[,;]",stack) if x.strip()],"description":[]}
            rows.append(current)
        elif current: current["description"].append(line)
    return rows
