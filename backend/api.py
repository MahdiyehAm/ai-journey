from pathlib import Path

from llm import chat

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

SYSTEM_PROMPT = (Path(__file__).parent / "prompts" / "system_v1.md").read_text()
class AskIn(BaseModel):
    doc_id: int
    question: str

class AskOut(BaseModel):
    answer: str
    input_tokens: int
    output_tokens : int

@app.post('/ask')
def ask(body: AskIn) -> AskOut:
    if body.doc_id not in db:
        raise HTTPException(status_code = 404, detail= "Not Found")
    doc = db[body.doc_id]
    user_message = f"""
        <documents>
            <document source="{doc.title}">{doc.content}</document>
        </documents>
        <question>{body.question}</question>
    """
    print("=" * 60)
    print(user_message)
    print("=" * 60)
    text, _, usage = chat([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ], temperature=0)

    return AskOut(answer = text, input_tokens=usage.prompt_tokens, output_tokens=usage.completion_tokens)