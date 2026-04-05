from fastapi import FastAPI
from contextlib import asynccontextmanager
import logging
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import router

@asynccontextmanager
async def lifespan(app:FastAPI):
    logging.info("App started..")
    try:
        print("app started..")
    except Exception as e:
        logging.error("error occured while starting app")

    yield   # <-- REQUIRED

    logging.info("App shutting down..")
    print("App shutting down..")


# app defined
app = FastAPI(
    title=" AI Resume Analyzer ",
    description="AI based resume analyser",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# middlewares
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows specific origins
    allow_credentials=True,  # Allows cookies, authorization headers, etc.
    allow_methods=["*"],  # Allows all methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allows all headers
)

app.include_router(router,prefix="/api")

