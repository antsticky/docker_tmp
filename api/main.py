from fastapi import FastAPI, WebSocket, Depends
import asyncpg
from api.crud import get_users, get_posts
from api.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
clients = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db(): 
    db = SessionLocal() 
    try: 
        yield db
    finally: db.close()

@app.on_event("startup")
async def startup():
    app.state.db = await asyncpg.connect("postgresql://myuser:mypassword@postgres_db:5432/mydatabase")
    await app.state.db.add_listener("table_change_channel", notify_clients)

async def notify_clients(conn, pid, channel, payload):
    for ws in clients:
        await ws.send_text(payload)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except:
        clients.remove(websocket)


@app.get("/users")
def read_users(db: Session = Depends(get_db)):
    return get_users(db)

@app.get("/posts")
def read_posts(db: Session = Depends(get_db)):
    return get_posts(db)