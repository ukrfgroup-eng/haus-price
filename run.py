import os
import json
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI()

app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

def load_config(filename):
    with open(os.path.join(BASE_DIR, "config", filename), "r", encoding="utf-8") as f:
        return json.load(f)

NAVIGATION = load_config("navigation.json")
MAIN = load_config("main.json")
AUTH = load_config("auth.json")
CATALOG = load_config("catalog.json")
MAINTENANCE = load_config("maintenance.json")

templates.env.globals["navigation"] = NAVIGATION
templates.env.globals["main"] = MAIN
templates.env.globals["auth"] = AUTH
templates.env.globals["catalog"] = CATALOG
templates.env.globals["maintenance"] = MAINTENANCE

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/auth", response_class=HTMLResponse)
async def auth(request: Request):
    return templates.TemplateResponse("auth.html", {"request": request})

@app.get("/catalog", response_class=HTMLResponse)
async def catalog(request: Request):
    return templates.TemplateResponse("catalog.html", {"request": request})

@app.get("/maintenance", response_class=HTMLResponse)
async def maintenance(request: Request, q: str = ""):
    return templates.TemplateResponse("maintenance.html", {"request": request, "query": q})

# Заглушка для поиска (перенаправляем на maintenance)
@app.get("/search", response_class=HTMLResponse)
async def search(request: Request, q: str = ""):
    return templates.TemplateResponse("maintenance.html", {"request": request, "query": q})

# Все остальные маршруты пока ведём на maintenance
@app.get("/{path:path}", response_class=HTMLResponse)
async def catch_all(request: Request, path: str):
    return templates.TemplateResponse("maintenance.html", {"request": request})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)