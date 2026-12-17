from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from datetime import datetime

app = FastAPI(title="Premi Sri Luxmi Portfolio API")

# Enable CORS so the frontend can communicate with the FastAPI backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for contact messages (replace with a database later if needed)
messages_db = []


class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    message: str


@app.get("/")
def read_root():
    return {"status": "online", "message": "Premi Sri Luxmi Portfolio API is running."}


@app.get("/api/tools")
def get_tools():
    return [
        {"technology": "HTML", "description": "Working knowledge"},
        {"technology": "CSS", "description": "Working knowledge"},
        {"technology": "JavaScript", "description": "Learning"},
        {"technology": "Python", "description": "Working knowledge"},
        {"technology": "Flask", "description": "Project experience"},
        {"technology": "SQL / MySQL", "description": "Fundamentals"},
        {"technology": "React", "description": "Exploring"},
        {"technology": "Power BI", "description": "Learning"},
        {"technology": "Figma", "description": "Familiar"},
    ]


@app.post("/api/contact")
def submit_contact(payload: ContactMessage):
    if not payload.name.strip() or not payload.message.strip():
        raise HTTPException(status_code=400, detail="Name and message cannot be empty.")

    entry = {
        "id": len(messages_db) + 1,
        "name": payload.name.strip(),
        "email": payload.email,
        "message": payload.message.strip(),
        "submitted_at": datetime.utcnow().isoformat() + "Z",
    }
    messages_db.append(entry)
    print(f"New message received from {entry['name']} ({entry['email']}): {entry['message']}")

    return {
        "status": "success",
        "message": "Thank you for reaching out! Your message has been received.",
        "data": entry,
    }


@app.get("/api/messages")
def list_messages():
    return {"count": len(messages_db), "messages": messages_db}