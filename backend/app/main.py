from fastapi import FastAPI
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
client = MongoClient(MONGO_URI)
db = client["Cluster0"]

app = FastAPI()

# @app.get("/")
# def read_root():
#     return {"message": "Hello, NotebookLM inspired system is up!"}

@app.get("/")
def read_root():
    return {"message": "Hello with DB!"}
