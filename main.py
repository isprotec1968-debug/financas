from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI()

# Caminho para a pasta 'public'
frontend_path = os.path.join(os.path.dirname(__file__), "frontend/public")

# Montar a pasta 'public' como estática
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

# Rota para abrir o index.html
@app.get("/")
def serve_index():
    return FileResponse(os.path.join(frontend_path, "index.html"))
