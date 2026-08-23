from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn
from contextlib import asynccontextmanager
from app.db.database import engine
from app.web.routers import web_routers

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Project started")
    print(engine)
    
    yield
    print("Project stoppes")


app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(web_routers)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)