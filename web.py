import os
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from openai import OpenAIError
from pydantic import BaseModel
from approvals import connect, save, decide
from tracing import run_traced

app = FastAPI()

class Complaint(BaseModel):
    email: str
    complaint: str

class Decision(BaseModel):
    approve: bool

def check(key):
    if not os.getenv("APPROVER_KEY") or key != os.environ["APPROVER_KEY"]:
        raise HTTPException(401, "Wrong approver key")

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/investigate")
def investigate_route(c: Complaint, x_key: str = Header("")):
    check(x_key)
    try:
        proposal, stats = run_traced(c.email, c.complaint[:1000])
    except OpenAIError as e:
        print("AI error:", type(e).__name__, e)
        raise HTTPException(503, "The AI service is unavailable. Try again later.")
        save(connect(), proposal)
    return {"proposal": proposal, "stats": stats}

@app.get("/proposals")
def proposals(x_key: str = Header("")):
    check(x_key)
    return connect().execute("SELECT * FROM proposals WHERE status = 'pending'").fetchall()

@app.post("/proposals/{pid}")
def decide_route(pid: int, d: Decision, x_key: str = Header("")):
    check(x_key)
    return {"result": decide(connect(), pid, d.approve)}