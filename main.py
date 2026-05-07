from fastapi import FastAPI
from database import engine, Base
from routers import routing
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI()
# This line creates the tables in the database if they don't exist
Base.metadata.create_all(bind=engine)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(routing.router)
