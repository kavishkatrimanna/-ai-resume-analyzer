import re
CATEGORIES={
"programming":["python","java","c++","c#","javascript","typescript","kotlin","swift","go","rust"],
"web":["html","css","react","next.js","node.js","angular","vue.js","fastapi","django","flask","rest api","graphql"],
"databases":["sql","mysql","postgresql","mongodb","sqlite","redis","oracle"],
"ai_ml":["machine learning","deep learning","artificial intelligence","natural language processing","computer vision","tensorflow","pytorch","scikit-learn","pandas","numpy"],
"cloud":["aws","azure","google cloud","gcp"],
"devops":["docker","kubernetes","jenkins","ci/cd","github actions","terraform"],
"tools":["git","github","gitlab","jira","postman","linux","vs code"],
"data":["data science","data analysis","power bi","tableau","excel"],
"methodologies":["agile","scrum","kanban","waterfall","uml"]}
def has(text,skill):
    return re.search(r"(?<![A-Za-z0-9+#])"+re.escape(skill)+r"(?![A-Za-z0-9+#])",text,re.I) is not None
def extract(text):
    return sorted({s for group in CATEGORIES.values() for s in group if has(text,s)})
def by_category(text):
    return {k:sorted(s for s in v if has(text,s)) for k,v in CATEGORIES.items() if any(has(text,s) for s in v)}
