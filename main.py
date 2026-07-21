from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from database import Base, engine

# Import routers
from routes.auth import router as auth_router
from routes.todo import router as todo_router
from routes.users import router as users_router


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"


# ==========================================
# CREATE DATABASE TABLES
# ==========================================

Base.metadata.create_all(bind=engine)


# ==========================================
# CREATE FASTAPI APP
# ==========================================

app = FastAPI(
    title="To-Do App",
    description="To-Do Application with JWT Authentication",
    version="1.0.0",
)


# ==========================================
# MOUNT STATIC FILES
# ==========================================

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static",
)


# ==========================================
# TEMPLATES
# ==========================================

templates = Jinja2Templates(
    directory=str(TEMPLATES_DIR)
)


# ==========================================
# INCLUDE ROUTERS
# ==========================================

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"],
)

app.include_router(
    todo_router,
    prefix="/todo",
    tags=["To-Do"],
)

app.include_router(
    users_router,
    prefix="/users",
    tags=["Users"],
)


# ==========================================
# HOME PAGE
# ==========================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
        },
    )


# ==========================================
# LOGIN PAGE
# ==========================================

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
        },
    )


# ==========================================
# REGISTER PAGE
# ==========================================

@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse(
        "register.html",
        {
            "request": request,
        },
    )


# ==========================================
# DASHBOARD PAGE
# ==========================================

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
        },
    )


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }