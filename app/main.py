import os
from fastapi import FastAPI, Depends, HTTPException, Request, Form
from fastapi.responses import HTMLResponse, FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from . import crud, schemas, models, auth, database
from .database import get_db, init_db
from starlette.middleware.cors import CORSMiddleware

app = FastAPI(title="QR Auth & Tracking")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/items/", response_model=schemas.ItemOut)
def create_item(name: str = Form(...), description: str = Form(None), serial_number: str = Form(None), db: Session = Depends(get_db)):
    item_in = schemas.ItemCreate(name=name, description=description, serial_number=serial_number)
    item = crud.create_item(db, item_in)
    return item

@app.get("/items/{item_id}", response_model=schemas.ItemOut)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.get("/verify/{auth_code}", response_model=schemas.VerifyOut)
def verify(auth_code: str, db: Session = Depends(get_db)):
    result = crud.verify_item(db, auth_code)
    if not result:
        raise HTTPException(status_code=404, detail="Not authentic or not found")
    return result

@app.patch("/items/{item_id}/status", response_model=schemas.ItemOut)
def update_status(item_id: int, status: schemas.StatusUpdate, db: Session = Depends(get_db)):
    item = crud.update_status(db, item_id, status.status)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

# Auth endpoints
@app.post("/token")
def login_for_access_token(form_data: auth.OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = auth.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/me")
def read_me(current_user: auth.User = Depends(auth.get_current_user)):
    return {"username": current_user.username}

@app.get('/qr/{filename}', response_class=FileResponse)
def qr_image(filename: str):
    path = os.path.join(BASE_DIR, 'static', 'qr', filename)
    return FileResponse(path)