from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(title="Handbook API")

class DocumentIn(BaseModel):      # like a Zod schema / TS interface
    title: str
    content: str

class Document(DocumentIn):
    id: int

db: dict[int, Document] = {}      # in-memory "database"
next_id = 1

@app.post("/documents", status_code=201)
def create_document(doc: DocumentIn) -> Document:
    global next_id
    new_doc = Document(id=next_id, **doc.model_dump())   # like {id, ...doc} in JS
    db[next_id] = new_doc
    next_id += 1
    return new_doc

@app.get("/documents")
def list_documents() -> list[Document]:
    return list(db.values())

@app.get("/documents/{doc_id}")
def get_document(doc_id: int) -> Document:
    if doc_id not in db:
        raise HTTPException(status_code = 404, detail= "Not Found")
    return db[doc_id]